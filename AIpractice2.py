from groq import Groq

client = Groq(api_key = 'YOUR API KEY HERE')

while True:
    question = input("Import a txt file and I will summarize it for you: ")

    if question.lower() == 'quit':
        print(["Goodbye! Press run again to import {question}"])
        break

    file_open = open(question, 'r')
    file_read = file_open.read()
    file_close = file_open.close()

    response = client.chat.completions.create(model = "llama-3.3-70b-versatile", messages = [{"role" : "user", "content" : file_read}])
    result = response.choices[0].message.content

    print(result)

    file_write1 = open('/Users/aidanfarwell/Desktop/Result.txt', 'w')
    file_write2 = file_write1.write(result)
    file_write3 = file_write1.close()

    followup = input("would you like to retry for a different result(y/n): ")
   
    if followup == ('n').lower():
        print("Godbye")
        break
    if followup == ('y').lower():
        print[("Try {question} again")]
