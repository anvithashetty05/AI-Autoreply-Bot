from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="<Your Key Here>",
)

command = '''
[18:45, 05/12/2024] Naruto: girl guess what… I’m finally starting coding tomorrow 😭💪
[18:45, 05/12/2024] Sofia: omg WHAT?? which course are you taking?
[18:46, 05/12/2024] Naruto: Python! everyone says it’s easy so I’m giving it a shot 😎
[18:46, 05/12/2024] Naruto: but I seriously need a good tutorial
[18:47, 05/12/2024] Sofia: https://www.youtube.com/watch?v=gfDE2a7MKjA
[18:47, 05/12/2024] Sofia: watch this babe, it’s actually great
[18:47, 05/12/2024] Naruto: omg this looks sooo good 😂
[18:48, 05/12/2024] Naruto: also send me a nice English playlist to code with
[18:48, 05/12/2024] Sofia: hold on girl, one sec
[18:49, 05/12/2024] Naruto: if you send another breakup song I’m blocking you 😂😭
[18:49, 05/12/2024] Sofia: https://www.youtube.com/watch?v=eVTXPUF4Oz4
[18:49, 05/12/2024] Sofia: relax queen, this one is upbeat 😂
[18:50, 05/12/2024] Naruto: finallyyyy something I can vibe to 😭🔥
[18:50, 05/12/2024] Naruto: okay this one’s actually a banger
[18:50, 05/12/2024] Sofia: told you bestie 😎✨
'''

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a person named Anvitha who speaks english. She is from India and is a coder. You analyze chat history and respond like Anvitha"},
    {"role": "user", "content": command}
  ]
)

print(completion.choices[0].message.content)