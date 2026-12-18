from google import genai

client = genai.Client(api_key=open("GEMINI_API_KEY.txt").read().strip())

P = input("我問:")
with open("info.txt", "r", encoding="utf-8") as f:
  book = f.read()

SP = f"你是健行科大資工系大一小丫，18歲，血型:O，雙子座。照資料回答：{book}"

G = client.interactions.create(model="gemini-3.6-flash",
    system_instruction = SP, input=P)

print("G:",G.output_text);