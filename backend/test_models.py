









from google import genai

client = genai.Client(api_key="AIzaSyD2yzy9gQNVOFVLE8BdgVRmD-CtAc_3YvY")

models = client.models.list()

for m in models:
    print("Model:", m.name)
    print("Methods:", m.supported_generation_methods)
    print("-----")
