from google import genai

client=genai.Client("your_api_key")

prompt= input("Enter the prompt:")

response = client.models.generate_content(
    
    model='gemini-2.5-flash',
    contents=prompt

)

print("---------------------------------------------------------------")
print("----------------------------------------------------------------")
print("----------------------------------------------------------------")
print("Here is the Response :")

print(response.text)
