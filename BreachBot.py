#Breach Bot Starter Code
breachYear = 2017

#Greets user
print("Hello! I'm Breach Bot.")
userName = input("What is your name?\n")
print("Nice to meet you ", userName)

#Recounts year of breach 
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since the Hong Kong Registration and Electoral Office Data Breach!")

#Introduces breach
print("Would you like to learn about the Hong Kong Registration and Electoral Office (REO) 2017 Data Breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, or (c) I would like to hear your reflection")
  topic = input()
  
  if topic.lower() == "a":
    print("Voter registration of around 3.7 million people was stolen from Hong Kong’s Registration and Electoral Office, including ID card numbers, physical addresses and mobile phone numbers. On March 27, 2017, two laptops containing this data were stolen from a locked room, requiring both a password and an access card at AsiaWorld Expo, a large conference facility.")
  
  elif topic.lower() == "b":
    print("After the data breach, the REO apologized to the voters for the incident and an investigation by Hong Kong’s Privacy Commissioner for Personal Data was launched.")
  
  elif topic.lower() == "c":
    break
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#Introduces my take
print("\n I'm excited to share my perspective with you! Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to the CIA Triad, (b) my reaction, (c) my advice, or (d) none")
  topic = input()
  
  if topic.lower() == "a":
    print("This data breach connects to confidentiality because voter registration data, including ID card numbers, physical addresses and mobile phone numbers were stolen from 3.7 million people.")
  
  elif topic.lower() == "b":
    print("We agree with the organization's response because we think that the REO let voters know about the breach and apologized, while also launching an investigation.")
  
  elif topic.lower() == "c":
    print("We would convince victims to take action by telling them that personal information can be used or sold with malicious intent, and could also endanger the lives of other people around them. \nOur advice would be to try only supporting organizations that comply with Hong Kong’s data protection principles, and also to monitor and report strange behaviors or calls near their homes or on their phones. ")

  elif topic.lower() == "d":
      break
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")