# YOLO Detection Demo · 摄像头实时目标检测

用 Ultralytics YOLOv8 做摄像头实时推理的两个小 demo：目标检测、人体关键点。

```
Detection.py     YOLOv8 目标检测（80 类 COCO）
HumanPoint.py    YOLOv8-Pose 人体 17 关键点
```

## 运行

```bash
pip install -r requirements.txt
python Detection.py
# 或 Windows 双击 "Start Detection.bat"
```

首次运行会自动下载模型权重（约 130 MB / yolov8x）。想用轻量版就把代码里的 `yolov8x` 改成 `yolov8n`，速度快 10 倍左右，精度差一些。

## 操作

| 按键 | 作用 |
|---|---|
| `Enter` | 截图，存到 `./Cap/` |
| `ESC` | 退出 |
| `Ctrl+C` | 强制退出（关不掉时用） |

`Cap/` 目录不随仓库提交，里面的图片已被 `.gitignore` 忽略。

## 实现说明

两个脚本结构一样：`cv2.VideoCapture(0)` 逐帧读取 → `model(frame)` → `results[0].plot()` 拿到标注后的帧 → `cv2.imshow`。

`screenshot` 分支用时间戳做文件名，避免覆盖。

## 关于来源

这个项目起源于社团的 YOLOv8 系列课程（原始仓库在 gitcode）。当前仓库里：

- 两个 `.py` 在课程示例基础上做了修改：加了截图功能、修正了按键读取方式（原来每帧调了两次 `cv2.waitKey`，导致按键响应时灵时不灵）
- `README.md`、`.bat` 启动脚本、`Cap/` 目录结构为自己补充
- 模型权重使用 Ultralytics 官方发布权重，不随仓库分发

## 依赖

- Python >= 3.8
- `ultralytics`、`opencv-python`

## 许可证

MIT
