from funasr import AutoModel

# 加载模型（自动下载中文模型）
model = AutoModel(
    model="paraformer-zh",
    device="cpu",
    disable_update=True
)

# 1. 本地音频文件识别
print("=== 本地音频识别 ===")
audio_path = "test.wav"
result = model.generate(input=audio_path)
print(result)

# 2. 实时麦克风识别
print("\n=== 实时麦克风识别（按Ctrl+C停止）===")
result = model.generate(input="microphone")
print(result)