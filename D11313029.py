from google import genai
key = open('key.txt').read()
client = genai.Client(api_key=key)  #明碼,不佳
G = client.models.generate_content(           # 無狀態（Stateless）
    model = "gemini-3.7-flash",                     # 依需求調整使用的模型名稱
    contents = "健行科技大學成立於民國幾年?  10字以內簡答"
)
print("G:", G.text)
