# /// script
# requires-python = ">=3.12"
# dependencies = ["beautifulsoup4>=4.12", "html2text>=2024.2.26", "PySocks>=1.7.1", "pyyaml>=6.0"]
# ///

import base64
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import mail_pipeline
from mail_sources import dailydoseofds


class FakeClient:
    def __init__(self, messages=None, raw_map=None):
        self.messages = messages or []
        self.raw_map = raw_map or {}
        self.closed = False

    def connect(self):
        pass

    def list_starred_messages(self):
        return self.messages

    def fetch_raw_message(self, message_id):
        return self.raw_map.get(message_id, {"raw": ""})

    def close(self):
        self.closed = True


class MailPipelineTest(unittest.TestCase):
    def test_remote_list_follows_all_pages(self):
        client = mail_pipeline.GmailImapClient(
            {"email": "test@example.com", "app_password": "pwd", "imap_server": "imap.example.com", "imap_port": 993}
        )
        client.mail = unittest.mock.MagicMock()
        client.get_starred_mailbox = unittest.mock.MagicMock(return_value="[Gmail]/Starred")
        client.mail.select.return_value = ("OK", [b"100"])
        # Mock 60 UIDs to trigger batching (> 50)
        uids = [str(i).encode() for i in range(1, 61)]
        client.mail.uid.side_effect = [
            ("OK", [b" ".join(uids)]),  # SEARCH
            ("OK", [(b'1 (X-GM-MSGID 12345 BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)] {20}', b"From: a@b.com\r\n\r\n")]),  # batch 1
            ("OK", [(b'2 (X-GM-MSGID 67890 BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)] {20}', b"From: c@d.com\r\n\r\n")]),  # batch 2
        ]
        results = client.list_starred_messages()
        self.assertEqual(len(results), 2)
        self.assertEqual([r["id"] for r in results], [f"{12345:x}", f"{67890:x}"])
        self.assertEqual(client.mail.uid.call_count, 3)

    def test_sync_marks_unknown_sender_without_raw_fetch(self):
        data = mail_pipeline.empty_manifest()
        client = FakeClient(
            messages=[{
                "id": "unknown",
                "sender": "Other <news@example.com>",
                "subject": "Other",
                "date": "Mon, 10 Aug 2026 10:00:00 +0000",
            }]
        )

        self.assertEqual(mail_pipeline.sync(data, client), (1, 1))
        record = data["emails"]["unknown"]
        self.assertEqual(record["lifecycle"], "unhandled")
        self.assertIsNone(record["source_key"])

    def test_ddods_parser_filters_membership_footer(self):
        membership = base64.urlsafe_b64encode(b"https://www.dailydoseofds.com/membership").decode().rstrip("=")
        raw = (
            "Subject: Weekly\nFrom: avi@dailydoseofds.com\nDate: Mon, 10 Aug 2026 10:00:00 +0000\n"
            "MIME-Version: 1.0\nContent-Type: text/html; charset=utf-8\n\n"
            "<html><body><h2>First</h2><p>A</p><h2>Second</h2><p>B</p>"
            f'<h2><a href="https://click.kit-mail3.com/x/{membership}">Succeed in AI Engineering roles</a></h2>'
            "<p>Master full-stack AI engineering</p></body></html>"
        ).encode()
        metadata, articles = dailydoseofds.parse("abcdef123456", {"raw": base64.urlsafe_b64encode(raw).decode().rstrip("=")})
        self.assertEqual(metadata["formatted_date"], "2026-08-10")
        self.assertEqual([article["title"] for article in articles], ["First", "Second"])

    def test_article_filename_excludes_source_key(self):
        self.assertEqual(
            mail_pipeline.article_filename(
                "2026-08-10",
                " How to query billion+ rows on postgres without overhead ",
                "19febef2c6003814",
            ),
            "2026-08-10_How-to-query-billion+-rows-on-postgres-without-overhead_19febef2c6003814.md",
        )

    def test_reconcile_updates_only_archived_article(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "raw" / "articles"
            archive.mkdir(parents=True)
            record = mail_pipeline.new_email_record("mail")
            record["source_key"] = "dailydoseofds"
            record["articles"] = [
                {"id": "mail:1", "file": "kept.md", "status": "review", "title": "Kept"},
                {"id": "mail:2", "file": "skip.md", "status": "review", "title": "Skip"},
            ]
            data = mail_pipeline.empty_manifest()
            data["emails"]["mail"] = record
            (archive / "kept.md").write_text("# Kept\n", encoding="utf-8")
            staging = root / "Clippings" / "emails"
            (staging / "dailydoseofds").mkdir(parents=True)
            (staging / "dailydoseofds" / "skip.md").write_text("# Skip\n", encoding="utf-8")
            record["articles"][0]["staging_file"] = "dailydoseofds/kept.md"
            record["articles"][1]["staging_file"] = "dailydoseofds/skip.md"
            with patch.object(mail_pipeline, "ARCHIVE_DIR", archive), patch.object(mail_pipeline, "EMAILS_DIR", staging):
                self.assertEqual(mail_pipeline.reconcile(data), 1)
            self.assertEqual(record["articles"][0]["status"], "ingested")
            self.assertEqual(record["articles"][1]["status"], "review")
            self.assertEqual(record["lifecycle"], "review")

            (staging / "dailydoseofds" / "skip.md").unlink()
            with patch.object(mail_pipeline, "ARCHIVE_DIR", archive), patch.object(mail_pipeline, "EMAILS_DIR", staging):
                self.assertEqual(mail_pipeline.reconcile(data), 0)
            self.assertEqual(record["articles"][1]["status"], "rejected")
            self.assertEqual(record["articles"][1]["reason"], "manual_delete")

    def test_reconcile_preserves_routing_failure_for_retry(self):
        data = mail_pipeline.empty_manifest()
        record = mail_pipeline.new_email_record("mail")
        record.update({
            "source_key": "dailydoseofds",
            "lifecycle": "failed",
            "routing": "failed",
            "last_error": "temporary network error",
        })
        data["emails"]["mail"] = record

        self.assertEqual(mail_pipeline.reconcile(data), 0)
        self.assertEqual(record["lifecycle"], "failed")
        self.assertEqual(record["routing"], "failed")

    def test_route_retries_a_failed_message(self):
        data = mail_pipeline.empty_manifest()
        record = mail_pipeline.new_email_record("mail")
        record.update({
            "source_key": "test",
            "lifecycle": "failed",
            "routing": "failed",
            "attempts": 1,
            "last_error": "temporary network error",
        })
        data["emails"]["mail"] = record

        source = mail_pipeline.Source(
            key="test",
            addresses=(),
            domains=(),
            parser=lambda _message_id, _response: (
                {"sender": "test@example.com", "subject": "Test", "date": "Mon", "formatted_date": "2026-08-11"},
                [],
            ),
        )
        with tempfile.TemporaryDirectory() as temporary:
            staging = Path(temporary)
            with patch.object(mail_pipeline, "SOURCES_BY_KEY", {"test": source}), patch.object(mail_pipeline, "EMAILS_DIR", staging):
                self.assertEqual(mail_pipeline.route(data, FakeClient(raw_map={"mail": {"raw": ""}})), (1, 0))

        self.assertEqual(record["attempts"], 2)
        self.assertEqual(record["routing"], "parsed")
        self.assertEqual(record["lifecycle"], "ignored")
        self.assertIsNone(record["last_error"])

    def test_normalize_dedup_url_handles_domains_and_wechat(self):
        self.assertEqual(
            mail_pipeline.normalize_dedup_url("https://www.dailydoseofds.com/p/how-a-gpu-actually-works/?utm_source=email"),
            "dailydoseofds.com/p/how-a-gpu-actually-works",
        )
        self.assertEqual(
            mail_pipeline.normalize_dedup_url("http://daily-dose-of-data-science-1.ghost.io/p/how-a-gpu-actually-works"),
            "dailydoseofds.com/p/how-a-gpu-actually-works",
        )
        self.assertIsNone(mail_pipeline.normalize_dedup_url("https://mp.weixin.qq.com/s"))
        self.assertNotEqual(
            mail_pipeline.normalize_dedup_url("https://mp.weixin.qq.com/s?__biz=AAA&mid=1&idx=1&sn=xxx&chksm=111"),
            mail_pipeline.normalize_dedup_url("https://mp.weixin.qq.com/s?__biz=AAA&mid=2&idx=1&sn=yyy&chksm=222"),
        )
        self.assertIsNone(mail_pipeline.normalize_dedup_url("https://www.dailydoseofds.com/"))

    def test_dedup_three_levels_and_non_false_positives(self):
        shared_paragraphs = (
            "Here is something that confuses almost everyone who starts serving language models. "
            "You rent a top end data center GPU and load a seventy billion parameter model onto it. "
            "Doing arithmetic is cheap while fetching the numbers from high bandwidth memory is expensive. "
            "Every performance optimization technique reduces memory traffic across the bandwidth corridor. "
            "Arithmetic intensity determines whether a workload is compute bound or memory bound on modern accelerators."
        )
        revised_paragraphs = shared_paragraphs + (
            " In addition to the original techniques, applying momentum accelerates convergence along consistent gradient directions."
        )
        different_paragraphs = (
            "Temperature scales logits before applying the softmax function during autoregressive token decoding. "
            "Lower values sharpen the probability distribution toward greedy sampling while higher values flatten it."
        )

        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary) / "raw" / "articles"
            archive.mkdir(parents=True)
            (archive / "How a GPU Actually Works.md").write_text(
                '---\ntitle: "How a GPU Actually Works"\n'
                'source: "https://www.dailydoseofds.com/p/how-a-gpu-actually-works/"\n'
                "---\n\n" + shared_paragraphs + "\n",
                encoding="utf-8",
            )
            (archive / "2025-06-27_15-techniques-to-optimize-neural-network-training_197b30.md").write_text(
                '---\ntitle: "15 techniques to optimize neural network training"\n'
                'source_key: "dailydoseofds"\n'
                "---\n\n" + shared_paragraphs + "\n",
                encoding="utf-8",
            )
            (archive / "2026-06-14_7-LLM-generation-parameters_19ec7f.md").write_text(
                '---\ntitle: "7 LLM generation parameters"\n'
                'source_key: "dailydoseofds"\n'
                "---\n\n" + shared_paragraphs + "\n",
                encoding="utf-8",
            )
            (archive / "2026-05-01_Building-RAG-Systems-Part-1_abc.md").write_text(
                '---\ntitle: "Building RAG Systems - Part 1"\n'
                'source_key: "dailydoseofds"\n'
                "---\n\n" + different_paragraphs + "\n",
                encoding="utf-8",
            )

            data = mail_pipeline.empty_manifest()
            rec = mail_pipeline.new_email_record("m1")
            rec["articles"] = [{
                "id": "m1:1",
                "title": "Manifest Only Canonical",
                "file": "missing_renamed.md",
                "status": "ingested",
                "content_tier": "web_canonical",
                "canonical_url": "https://www.dailydoseofds.com/p/manifest-only-slug/",
            }]
            data["emails"]["m1"] = rec

            index = mail_pipeline.build_dedup_index(data, archive_dir=archive)

            # L1: canonical_url matches web clipping `source:`
            l1 = mail_pipeline.detect_duplicate(
                "GPU architecture, clearly explained",
                shared_paragraphs,
                canonical_url="https://dailydoseofds.com/p/how-a-gpu-actually-works?ref=mail",
                content_tier="web_canonical",
                index=index,
            )
            self.assertEqual(l1["status"], "exact_canonical_url")
            self.assertEqual(l1["matched_file"], "raw/articles/How a GPU Actually Works.md")
            self.assertGreaterEqual(l1["overlap_ratio"], 0.95)

            # L1: canonical_url matches manifest-only ingested record
            l1_manifest = mail_pipeline.detect_duplicate(
                "Another Title",
                different_paragraphs,
                canonical_url="https://www.dailydoseofds.com/p/manifest-only-slug/",
                content_tier="web_canonical",
                index=index,
            )
            self.assertEqual(l1_manifest["status"], "exact_canonical_url")
            self.assertEqual(l1_manifest["matched_file"], "raw/articles/missing_renamed.md")

            # L2: leading-count revision match (15 vs 16 techniques)
            l2_rev = mail_pipeline.detect_duplicate(
                "16 techniques to optimize neural network training",
                revised_paragraphs,
                index=index,
            )
            self.assertEqual(l2_rev["status"], "title_match")
            self.assertEqual(
                l2_rev["matched_file"],
                "raw/articles/2025-06-27_15-techniques-to-optimize-neural-network-training_197b30.md",
            )
            self.assertIn("改版", l2_rev["recommendation"])

            # L2: same title, totally different body even when candidate is web_canonical (7 LLM generation parameters vs Temperature)
            l2_diff = mail_pipeline.detect_duplicate(
                "7 LLM generation parameters!",
                different_paragraphs,
                content_tier="web_canonical",
                index=index,
            )
            self.assertEqual(l2_diff["status"], "title_match")
            self.assertEqual(l2_diff["overlap_ratio"], 0.0)
            self.assertIn("差异较大", l2_diff["recommendation"])

            # L3: different title, no canonical_url, high body overlap
            l3 = mail_pipeline.detect_duplicate(
                "Understanding Accelerator Memory Bandwidth",
                shared_paragraphs,
                index=index,
            )
            self.assertEqual(l3["status"], "content_overlap")
            self.assertGreaterEqual(l3["overlap_ratio"], 0.95)

            # Non-false-positive: Part 1 vs Part 2 with distinct body
            unique = mail_pipeline.detect_duplicate(
                "Building RAG Systems - Part 2",
                "Vector quantization compresses high dimensional embeddings into compact binary or product codes for fast recall "
                "across distributed approximate nearest neighbor search indices in production retrieval clusters.",
                index=index,
            )
            self.assertEqual(unique["status"], "unique")

    def test_route_and_status_emit_advisory_dedup_without_auto_reject(self):
        body = (
            "Here is something that confuses almost everyone who starts serving language models. "
            "You rent a top end data center GPU and load a seventy billion parameter model onto it. "
            "Doing arithmetic is cheap while fetching the numbers from high bandwidth memory is expensive. "
            "Every performance optimization technique reduces memory traffic across the bandwidth corridor."
        )
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "raw" / "articles"
            staging = root / "Clippings" / "emails"
            status_path = staging / ".pipeline" / "SYNC_STATUS.md"
            archive.mkdir(parents=True)
            status_path.parent.mkdir(parents=True)

            (archive / "How a GPU Actually Works.md").write_text(
                '---\ntitle: "How a GPU Actually Works"\n'
                'source: "https://www.dailydoseofds.com/p/how-a-gpu-actually-works/"\n'
                "---\n\n" + body + "\n",
                encoding="utf-8",
            )

            data = mail_pipeline.empty_manifest()
            record = mail_pipeline.new_email_record("maildup")
            record["source_key"] = "test"
            data["emails"]["maildup"] = record

            source = mail_pipeline.Source(
                key="test",
                addresses=(),
                domains=(),
                parser=lambda _mid, _resp: (
                    {"sender": "avi@dailydoseofds.com", "subject": "GPU", "date": "Thu, 19 Nov 2026", "formatted_date": "2026-11-19"},
                    [{
                        "title": "GPU architecture, clearly explained",
                        "body": body,
                        "canonical_url": "https://www.dailydoseofds.com/p/how-a-gpu-actually-works/",
                        "content_tier": "web_canonical",
                    }],
                ),
            )
            with (
                patch.object(mail_pipeline, "SOURCES_BY_KEY", {"test": source}),
                patch.object(mail_pipeline, "EMAILS_DIR", staging),
                patch.object(mail_pipeline, "ARCHIVE_DIR", archive),
                patch.object(mail_pipeline, "STATUS_PATH", status_path),
            ):
                self.assertEqual(mail_pipeline.route(data, FakeClient(raw_map={"maildup": {"raw": ""}})), (1, 1))
                mail_pipeline.rebuild_status(data)

                art = record["articles"][0]
                self.assertEqual(art["status"], "review")
                self.assertEqual(art["dedup"]["status"], "exact_canonical_url")
                staged_text = (staging / art["staging_file"]).read_text(encoding="utf-8")
                self.assertIn('dedup_status: "exact_canonical_url"', staged_text)
                self.assertIn("[DEDUP: exact_canonical_url]", staged_text)

                status_text = status_path.read_text(encoding="utf-8")
                self.assertIn("| 去重提示 |", status_text)
                self.assertIn("[DEDUP: exact_canonical_url]", status_text)

    def test_refresh_review_dedup_picks_up_newly_archived_article(self):
        body = (
            "Loop engineering wraps the base model call with context management, verification checks, "
            "hard iteration limits, and failure recovery mechanisms for reliable autonomous coding agents."
        )
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "raw" / "articles"
            staging = root / "Clippings" / "emails"
            archive.mkdir(parents=True)
            (staging / "dailydoseofds").mkdir(parents=True)
            staged = staging / "dailydoseofds" / "2026-12-02_Loop-engineering_m2.md"
            staged.write_text('---\ntitle: "Loop engineering"\n---\n\n' + body + "\n", encoding="utf-8")

            data = mail_pipeline.empty_manifest()
            rec = mail_pipeline.new_email_record("m2")
            rec["articles"] = [{
                "id": "m2:1",
                "title": "Loop engineering",
                "file": staged.name,
                "staging_file": f"dailydoseofds/{staged.name}",
                "status": "review",
                "dedup": {"status": "unique"},
            }]
            data["emails"]["m2"] = rec

            # Archive a matching article afterwards
            (archive / "2026-06-24_Loop-engineering.md").write_text(
                '---\ntitle: "Loop engineering, clearly explained!"\n---\n\n' + body + "\n",
                encoding="utf-8",
            )
            with patch.object(mail_pipeline, "ARCHIVE_DIR", archive), patch.object(mail_pipeline, "EMAILS_DIR", staging):
                refreshed = mail_pipeline.refresh_review_dedup(data)
            self.assertEqual(refreshed, 1)
            self.assertEqual(rec["articles"][0]["dedup"]["status"], "title_match")
            self.assertEqual(rec["articles"][0]["status"], "review")


if __name__ == "__main__":
    unittest.main()
