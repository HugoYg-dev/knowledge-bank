---
type: concept
tags:
- DeepLearning
- CV/data-augmentation
summary: 数据增强通过变换或构造训练样本增加多样性。变换后的标注要与任务一致，增强强度取决于样本中需要保留的信息。
aliases:
- Data Augmentation
- 数据增强
- 数据增广
- OCR 数据增强
- OCR数据增强
- 概念_OCR数据增强
- Mixup
- Mixup 训练
- 概念_Mixup训练
sources:
- wiki/sources/OCR的有效数据增强.md
- wiki/sources/PyTorch图像增强方法总结.md
- wiki/sources/目标检测入门_评测与训练技巧.md
- wiki/sources/PyTorch常用代码段合集.md
- wiki/sources/淘宝直播数字人_LLM文案生成技术.md
updated: '2026-12-02'
---

# 数据增强

数据增强（Data Augmentation）通过变换已有训练样本，或围绕已有样本构造变体，让模型在训练中接触到更多与任务相关的变化。选择方法时，先确定变化之后什么仍应被正确预测。例如，字迹变粗后金额应读作同一个数，裁剪检测图像后标注框要随目标移动。[[wiki/sources/OCR的有效数据增强]]、[[wiki/sources/目标检测入门_评测与训练技巧]]

## 图像和标注怎样一起变

- **图像外观**可以通过调节亮度、对比度、饱和度，以及添加模糊或噪声来改变。眼底图像示例还用随机旋转、裁剪、翻转和局部遮挡生成变体。[[wiki/sources/PyTorch图像增强方法总结]]
- **目标位置**随翻转或裁剪改变时，训练用的边界框也要作相应的几何变换，否则模型会收到位置错误的监督。[[concepts/概念_数据增强_检测|目标检测中的数据增强]] · [[wiki/sources/目标检测入门_评测与训练技巧]]
## Mixup

Mixup 是一种数据增强与正则化方法，它把同一批次的两张图像按比例混合，并让两个原标签按相同的比例参与训练。若混合系数为 0.7，第一张图像贡献 70% 的像素值，它的标签也占混合损失的 70%。[[wiki/sources/PyTorch常用代码段合集]]

在 PyTorch 示例中，每个批次从对称 Beta 分布采样一次混合系数，再随机打乱批内索引，为每张图像选一个配对样本。模型对混合图像做一次前向计算，再分别用两个原标签计算损失。

```python
weight = torch.distributions.Beta(alpha, alpha).sample().item()
partner = torch.randperm(images.size(0), device=images.device)
mixed_images = weight * images + (1 - weight) * images[partner]
scores = model(mixed_images)
loss = weight * loss_fn(scores, labels) + (1 - weight) * loss_fn(scores, labels[partner])
```

同一份代码合集还给出了 [[concepts/概念_Label_Smoothing_标签平滑|标签平滑]] 的实现。[[wiki/sources/PyTorch常用代码段合集]]

## 手写金额识别中的 OCR 数据增强

手写金额识别用增强模拟笔迹粗细和扫描质量的差异。案例使用已做对比度增强的灰度图（如经 CLAHE 处理），强度以字符仍可辨认为限。带词典的模型有时能借上下文猜出残缺字符，手写金额的增强尤其需要核对数字能否读清。[[wiki/sources/OCR的有效数据增强]]

| 手段 | 案例做法与限制 |
| --- | --- |
| 形态学 | 用 OpenCV 膨胀、腐蚀模拟粗细笔画。迭代过多可能抹掉细笔迹，该数据集将迭代次数设为 1。 |
| 噪声 | 用 RandomRain、RandomShadow 或 PixelDropout 改变局部像素，模拟黑色干扰线、褪色和复印造成的笔画断裂。案例调低了容易遮住文字的黑色雨线出现概率。 |
| 几何变换与模糊 | 用 ShiftScaleRotate 组合平移、缩放和旋转，用 Affine 做剪切。旋转或平移时给文字留白，避免字符移出图像。模糊强度也按可读性调整。 |

案例用 Albumentations 的 `Compose` 串联步骤，用 `OneOf` 将相似变换分组。每组按设定概率触发，触发时只选其中一种，以免同类扰动反复叠加。作者只增强四分之三的图像，其余保留原样。[[wiki/sources/OCR的有效数据增强]]

## 文本任务如何选择增强样本

淘宝直播团队针对口播文案中数字、英文和符号读错的问题，比较了通用增强与围绕已知错读场景的难样本增强。在这组文案改写实验里，人工精标基线准确率为 92%，通用增强后为 88%，针对难样本增强后为 95%。对这个任务，新增样本是否覆盖实际错读场景，直接影响了增强收益。[[wiki/sources/淘宝直播数字人_LLM文案生成技术]]
