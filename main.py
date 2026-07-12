
# score status:
# 1 = correct
# 0 = incorrect

import random

import sqlite3

import math

DB_NAME = 'app.db'

from flask import Flask, render_template, request, flash, session, redirect

app = Flask(__name__)

app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'

with sqlite3.connect(DB_NAME) as db:
  pass

from datetime import datetime


# function to create topic table:
def create_topic_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE Topic ( TopicID INTEGER PRIMARY KEY, TopicName TEXT)'
  )
  conn.commit()
  conn.close()

# function to add topic to database:
def add_topic(topicID, topicname):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'INSERT INTO Topic(TopicID, TopicName) VALUES(?, ?)',
      (topicID, topicname)
  )
  conn.commit()
  conn.close()

# function to delete topic table:
def delete_topic_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE Topic')
  conn.commit()
  conn.close()


# function to create subtopic table:
def create_subtopic_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE Subtopic ( SubtopicID INTEGER PRIMARY KEY, SubtopicName TEXT)'
  )
  conn.commit()
  conn.close()

# function to add subtopic to database:
def add_subtopic(subtopicID, subtopicname):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'INSERT INTO Subtopic(SubtopicID, SubtopicName) VALUES(?, ?)',
      (subtopicID, subtopicname)
  )
  conn.commit()
  conn.close()

# function to delete subtopic table:
def delete_subtopic_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE Subtopic')
  conn.commit()
  conn.close()


# function to create PMT table:
def create_PMT_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE PMT( TopicID INTEGER PRIMARY KEY, SheetLink TEXT, QuestionsLink TEXT )'
  )
  conn.commit()
  conn.close()

# function to add PMT links to database:
def add_PMT_link(topicID, sheetlink, questionlink):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
    'INSERT INTO PMT(TopicID, SheetLink, QuestionsLink ) VALUES(?, ?, ?)', (topicID, sheetlink, questionlink, )
  )
  conn.commit()
  conn.close()

# function to delete PMT table:
def delete_PMT_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE PMT')
  conn.commit()
  conn.close()


# function to create textbook table:
def create_textbook_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE TEXTBOOK ( SubtopicID INTEGER PRIMARY KEY, TextbookPages TEXT)'
  )
  conn.commit()
  conn.close()

# function to add textbook links to database:
def add_textbook_page(subtopicID, textbookpages):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
    'INSERT INTO TEXTBOOK(SubtopicID, TextbookPages) VALUES(?, ?)', (subtopicID, textbookpages, )
  )
  conn.commit()
  conn.close()

# function to delete textbook table:
def delete_textbook_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE TEXTBOOK')
  conn.commit()
  conn.close()


# function to create question table:
def create_question_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE Question ( QuestionID INTEGER PRIMARY KEY )'
  )
  conn.commit()
  conn.close()

# function to add question to database:
def add_question(questionID):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'INSERT INTO Question(QuestionID ) VALUES(?)',
      (questionID,)
      )
  conn.commit()
  conn.close()

# function to delete question table:
def delete_question_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE Question')
  conn.commit()
  conn.close()


# Function to delete score table:
def delete_score_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE Score')
  conn.commit()
  conn.close()

# function to add score table to database
def create_score_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE Score ( SubtopicID TEXT, UserID INTEGER, ScoreDateTime TEXT)'
  )
  conn.commit()
  conn.close()

# function to add score to database
def add_score(subtopicID, userID, datetime):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'INSERT INTO Score(SubtopicID, UserID, ScoreDateTime) VALUES(?, ?, ?)',
      (subtopicID, userID, datetime)
  )
  conn.commit()
  conn.close()


# Function to delete Questionscore table:
def delete_Questionscore_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE QuestionScore')
  conn.commit()
  conn.close()

# function to add Questionscore table to database
def create_Quesionscore_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE QuestionScore ( SubtopicID TEXT, UserID INTEGER, ScoreDateTime TEXT, QuestionNumberID TEXT, ScoreStatus INTEGER)'
  )
  conn.commit()
  conn.close()

# function to add Quesionscore to database
def add_Questionscore(subtopicID, userID, datetime, questionNumberID, scorestatuts):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'INSERT INTO QuestionScore(SubtopicID, UserID, ScoreDateTime, QuestionNumberID, ScoreStatus) VALUES(?, ?, ?, ?, ?)',
      (subtopicID, userID, datetime, questionNumberID, scorestatuts)
  )
  conn.commit()
  conn.close()


# function to add user table to database
def create_user_table():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute(
      'CREATE TABLE User ( UserID INTEGER PRIMARY KEY, UserEmail TEXT, UserFnam TEXT, UserSnam TEXT, UserPassword TEXT)'
  )
  conn.commit()
  conn.close()

#Function to delete user table:
def delete_table_user():
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('DROP TABLE User')
  conn.commit()
  conn.close()

# function to add user to user table
def login2(email, password):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('SELECT * FROM User WHERE User.UserEmail = ? AND User.UserPassword = ?',(email, password,))
  emailresults = curs.fetchall()
  return emailresults

# funtion to check validity of signup
def add_new_user_dynamic2(firstname, surname, email, password):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('SELECT User.UserEmail FROM User')
  emailRes = curs.fetchall()
  emailResL = []
  for i in emailRes:
    for j in i:
      emailResL.append(j)
  message = []
  if firstname == '':
    message.append('enter firstname')
  if surname == '':
    message.append('enter surname')
  if email == '':
    message.append('enter email')
  if email in emailResL:
    message.append('email already in use')
  if surname == '':
    message.append('enter surname')
  count = 0
  if len(password) < 8:
    message.append('password must have 8+ characters')
  for i in password:
    if i.isalpha() is True or i.isnumeric() is True:
      count += 1
  if count == len(password):
    message.append('password must contain a special character')
  return message



#render home page2
@app.route('/')
def renderHomePage():
  return render_template('index.html')


# render register page and add user to user table
@app.route('/register')
def renderSignupPage():
  return render_template('signup.html')

@app.route('/register', methods=['POST'])
def processSignupPage():
  fnam = request.form['fnam']
  snam = request.form['snam']
  email = request.form['email']
  password = request.form['password']

  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('SELECT User.UserEmail FROM User')
  emailRes = curs.fetchall()
  emailResL = []
  for i in emailRes:
    for j in i:
      emailResL.append(j)
  message = []
  if fnam == '':
    message.append('enter firstname')
  if snam == '':
    message.append('enter surname')
  if email == '':
    message.append('enter email')
  if email in emailResL:
    message.append('email already in use')
  count = 0
  if len(password) < 8:
    message.append('password must have 8+ characters')
  for i in password:
    if i.isalpha() is True or i.isnumeric() is True:
      count += 1
  if count == len(password):
    message.append('password must contain a special character')

  if message == []:
    conn = sqlite3.connect(DB_NAME)
    curs = conn.cursor()
    curs.execute('SELECT * FROM User')
    results = curs.fetchall()
    if results == []:
      UserID = 1
    else:
      UserID = results[-1][0] + 1
    curs.execute(
        'INSERT INTO User(UserID, UserEmail, UserFnam, UserSnam, UserPassword) VALUES(?, ?, ?, ?, ?)',
        (UserID, email, fnam, snam, password))
    conn.commit()
    conn.close()
    session['email'] = email
    return redirect('/profile')
  else:
    return render_template('signup.html', message=message)


#render login page and login user
@app.route('/login')
def renderLoginPage():
  return render_template('login.html')

@app.route('/login', methods=['POST'])
def processLoginForm():
  email = request.form['email']
  password = request.form['password']
  loginResult = login2(email, password)

  if loginResult == []:
    message = 'email or password incorrect'
    return render_template('login.html', message=message)

  else:
    session['email'] = email

    return redirect('/profile')


# render profile page
@app.route('/profile')
def renderProfilePage():

  email = session['email']
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('SELECT UserFnam, UserID FROM User WHERE User.UserEmail = ?',
                (email, ))
  results = curs.fetchall()
  fnam = results[0][0]
  userid = results[0][1]
  message = 'Welcome ' + fnam + '!'


  green, orange, red, grey, totalTasks = getBestScore(userid)


  return render_template('profile.html', message = message, green = green, orange = orange, red = red, grey = grey, totalTasks = totalTasks)



# render tasklist page
@app.route('/tasklist')
def renderTasklistPage():
  email = session['email']
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('SELECT * FROM Topic')
  topics = curs.fetchall()
  curs.execute('SELECT * FROM Subtopic')
  subtopics = curs.fetchall()
  list = []
  # list = [topic name, topic number,  topic list]
  # subtopic list = [(subtopic number, subtopic name) for every subtopic in that topic]


  for i in topics:
    subtopicsList = []
    for j in subtopics:
      if int(str(j[0])[0]) == i[0]:
        subtopicsList.append(j)
    list.append((i[1], i[0],  subtopicsList))
  

  return render_template('tasklist.html', list=list)


# render quiz page 
@app.route('/task')
def renderTaskPage():
  subtopicID = request.args.get('subtopicID')
  session['sessionSubtopicID'] = subtopicID
  questions = getQuestions(subtopicID)
  session['sessionQuestions'] = questions
  if subtopicID == '0':
    subtopicname = 'Mistakes Task'
  else:
    conn = sqlite3.connect(DB_NAME)
    curs = conn.cursor()
    curs.execute('SELECT SubtopicName FROM Subtopic WHERE Subtopic.SubtopicID = ?', (subtopicID,))
    results = curs.fetchall()
    subtopicname = results[0][0]
    conn.commit()
    conn.close()

  done = False

  return render_template('task.html', subtopicname = subtopicname, questions = questions, done = done)

@app.route('/task', methods=['POST'])
def processTaskPage():
  currentUser = session['email']
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('SELECT * FROM User')
  results2 = curs.fetchall()
  emaillist = []
  for i in results2:
    emaillist.append(i[1])
  ind = emaillist.index(currentUser)
  userID = results2[ind][0]

  questions = session.get('sessionQuestions')
  questions2 = []
  for i in questions: # type: ignore
    questions2.append(i)

  message, message2, score, percentage, done = CalculateScore(questions2, userID)

  return render_template('task.html', message = message, score = score, percentage = str(percentage) + '%', message2 = message2, done = done)


# render resource page
@app.route('/resources') 
def renderResoucePage():
  topicID = request.args.get('topic')
  conn = sqlite3.connect(DB_NAME)

  curs = conn.cursor()
  curs.execute(
    'SELECT TopicName, SheetLink, QuestionsLink FROM Topic, PMT WHERE Topic.TopicID = ? AND Topic.TopicID = PMT.TopicID', (topicID,)
    )
  list = curs.fetchall()[0]
  # list = [topicname, sheetlink, questionslink]
  textbookpages = []
  for i in range(1, 7):
    subtopicID = str(topicID) + str(i)
    curs.execute(
      'SELECT SubtopicName, TextbookPages FROM Subtopic, Textbook WHERE Subtopic.SubtopicID = Textbook.SubtopicID AND Subtopic.SubtopicID = ?', (subtopicID, )
    )
    results = curs.fetchall()
    if results != []:
      textbookpages.append(results[0])
  

  conn.commit()
  conn.close()
  return render_template('resources.html', list = list, textbookpages = textbookpages)
 

# function to get pie chart values:
def getBestScore(userid):
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  scoredict = {}
  scoreList = []
  curs.execute('SELECT * FROM Score WHERE Score.UserID = ?', (userid, ))
  scores = curs.fetchall()
  
  for i in scores:
    subtopicID = i[0]
    dateTime = i[2]
    curs.execute('SELECT ScoreStatus FROM QuestionScore WHERE QuestionScore.SubtopicID = ? AND QuestionScore.UserID = ? AND QuestionScore.ScoreDateTime = ?', (subtopicID, userid, dateTime))
    scoreStatuss = curs.fetchall()
    total = 0
    correct = 0
    for j in scoreStatuss:
      if j[0] == 1:
        correct += 1
      total += 1
    if total == 0:
      percentage = 0.0
    else:
      percentage = round((correct / total * 100), 1)
    subtopicScore = []
    subtopicScore.append(subtopicID)
    subtopicScore.append(percentage)
    scoreList.append(subtopicScore)

  for i in scoreList:
    if i[0] in scoredict.keys():
      if i[1] > scoredict[i[0]]:
        scoredict[i[0]] = i[1]
    else:
      scoredict[i[0]] = i[1]
  curs.execute('SELECT * FROM Subtopic')
  totalTasks = len(curs.fetchall())
  green = 0
  orange = 0
  red = 0
  grey = totalTasks
  for i in scoredict:
    if scoredict[i] == 100.0:
      green += 1
      grey -= 1
    elif scoredict[i] >= 70.0:
      orange += 1
      grey -= 1
    else:
      red += 1
      grey -= 1

  return green, orange, red, grey, totalTasks


# function to calulate score and messages:
def CalculateScore(questions, userID):
  right = 0
  message = []
  now = datetime.now()
  dt_string = now.strftime("%d/%m/%Y %H:%M:%S")
  subtopicID = session.get('sessionSubtopicID')
  add_score(subtopicID, userID, dt_string)

  for i in range(len(questions)):
    variable = 'answer' + questions[i][3]
    givenAnswer = request.form[variable]
    givenAnswer = givenAnswer.replace('\\right)', ')')
    givenAnswer = givenAnswer.replace('\\left(', '(')
    if 'frac' in givenAnswer:
      if '{' not in givenAnswer:
        if '-' in givenAnswer:
          givenAnswer = '-\\frac{' + givenAnswer[6] + '}{' + givenAnswer[7] +'}'
        else:
          givenAnswer = '\\frac{' + givenAnswer[5] + '}{' + givenAnswer[6] +'}'
    correctAnswer = questions[i][1]
    list = []
    if givenAnswer == correctAnswer:
      right += 1
      add_Questionscore(subtopicID, userID, dt_string, questions[i][2], 1)
      list.append(questions[i][0])
      list.append(questions[i][3])
      list.append('correct')
      list.append('you said \(' + givenAnswer + '\).') # type: ignore
      message.append(list)
    elif givenAnswer == '':
      add_Questionscore(subtopicID, userID, dt_string, questions[i][2], 0)
      list.append(questions[i][0])
      list.append(questions[i][3])
      list.append('incorrect')
      list.append('you did not give an answer, the correct answer was \(' + correctAnswer + '\).') # type: ignore
      message.append(list)
    else:
      add_Questionscore(subtopicID, userID, dt_string, questions[i][2], 0)
      list.append(questions[i][0])
      list.append(questions[i][3])
      list.append('incorrect')
      list.append('you said \(' + givenAnswer + '\), the correct answer was \(' + correctAnswer + '\).') # type: ignore
      message.append(list)

  score = str(right) + '/' + str(len(questions))
  percentage = round((right / (len(questions)) * 100), 1)
  if percentage == 100:
    message2 = 'Phenomenal'
  elif percentage > 80:
    message2 = 'Well done!'
  elif percentage > 60:
    message2 = 'Good job'
  else:
    message2 = 'Better luck next time'
  done = True

  return message, message2, score, percentage, done


# function to get questionIDs of badly done questions:
def MistakesTask(userID):    
  conn = sqlite3.connect(DB_NAME)
  curs = conn.cursor()
  curs.execute('SELECT QuestionNumberID FROM QuestionScore WHERE UserID = ? AND ScoreStatus = 0', (userID, ))
  results = curs.fetchall()
  questionids = []
  for i in results:
    questionids.append(int(i[0][:3]))
  print('questionIDs = ', questionids)
  questionids.sort()
  CountDictionary = {}
  current = 0
  for i in questionids:
    if i == current:
      count = CountDictionary[str(i)]
      CountDictionary.update({str(i): count + 1})
    else:
      CountDictionary.update({str(i): 1})
      current = i

  if len(CountDictionary) < 10:
    return -1
  if len(CountDictionary) == 10:
    keys = []
    for i in CountDictionary.keys():
      keys.append(i)
    conn.commit()
    conn.close()
    return keys
  
  else:
    keys = []
    for i in CountDictionary.keys():
      keys.append(i)
    values = []
    for i in CountDictionary.values():
      values.append(i)
    SortedDictionary = {}
    sortedvalues = sorted(values, reverse = True)
    for i in range(10):
      count = 0
      found = False
      while found == False:
        if sortedvalues[i] == CountDictionary[keys[count]]:
          SortedDictionary.update({keys[count]: values[count]})
          CountDictionary.update({keys[count]: -1})
          found = True
        count += 1
        if count == len(keys):
          found = True
    newkeys = []
    for i in SortedDictionary.keys():
      newkeys.append(i)
    conn.commit()
    conn.close()
    return newkeys
  

# get selection of questions
def getQuestions(subtopicID):
  results = []
# results = [(question, answer, questionNumberID, questionnumber, )]

  if subtopicID == '0':
    email = session['email']
    conn = sqlite3.connect(DB_NAME)
    curs = conn.cursor()
    curs.execute('SELECT UserID FROM User WHERE User.UserEmail = ?',
                 (email, ))
    userID = curs.fetchall()
    conn.commit()
    conn.close()
    questions = MistakesTask(userID[0][0])
    if questions == -1:
      results = -1
    else:
      count = 1
      for i in questions:
        list = generateQuestions(i)
        list.append(i) # type: ignore
        list.append(str(count)) # type: ignore
        count += 1
        results.append(list)
    
  elif subtopicID == '11':
    count = 1
    for i in range(1, 5):
      for j in range(2):
        questionNumberID = '11' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '12':
    count = 1
    for i in range(1, 3):
      for j in range(3):
        questionNumberID = '12' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '13':
    count = 1
    for i in range(1, 3):
      for j in range(3):
        questionNumberID = '13' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '14':
    count = 1
    for i in range(1, 4):
      for j in range(3):
        questionNumberID = '14' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '15':
    count = 1
    for i in range(1, 4):
      for j in range(3):
        questionNumberID = '15' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1
      
  elif subtopicID == '21':
    count = 1
    for i in range(1, 4):
      for j in range(3):
        questionNumberID = '21' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '22':
    count = 1
    for i in range(1, 3):
      for j in range(3):
        questionNumberID = '22' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '23':
    count = 1
    for i in range(1, 4):
      for j in range(3):
        questionNumberID = '23' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '31':
    count = 1
    for i in range(1, 4):
      for j in range(3):
        questionNumberID = '31' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1
  
  elif subtopicID == '32':
    count = 1
    for i in range(1, 4):
      for j in range(3):
        questionNumberID = '32' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1
  
  elif subtopicID == '41':
    count = 1
    for i in range(1, 5):
      for j in range(2):
        questionNumberID = '41' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1
  
  elif subtopicID == '42':
    count = 1
    for i in range(1, 3):
      for j in range(3):
        questionNumberID = '42' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1
    
  elif subtopicID == '43':
    count = 1
    for i in range(1, 3):
      for j in range(3):
        questionNumberID = '43' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  elif subtopicID == '44':
    count = 1
    for i in range(1, 4):
      for j in range(3):
        questionNumberID = '44' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1
    
  elif subtopicID == '45':
    count = 1
    for i in range(1, 3):
      for j in range(3):
        questionNumberID = '45' + str(i) + str(j)
        list = generateQuestions(questionNumberID[:3])
        list.append(questionNumberID) # type: ignore
        list.append(str(count)) # type: ignore
        results.append(list)
        count += 1

  return results


# new generate general quesitons:
def generateQuestions(questionID):
  if questionID == '111':
    a = random.randint(1, 9)
    b = random.randint(2, 9)
    c = random.randint(1, 9)
    d = random.randint(2, 9)
    question = 'Simplify \((' + str(a) + '+' + str(b) + ' i ) - (' + str(c) + '+' + str(d) + 'i )\), giving your answer in the form \(a + b i \).' # type: ignore
    if b-d == 1:
      answer = str(a-c)+ '+' + 'i' # type: ignore
    elif d-b == 1:
      answer = str(a-c)+ '-' + 'i' # type: ignore
    elif b < d:
      answer = str(a-c) + '-' + str(b-d)[1:] + 'i' # type: ignore
    else:
      answer = str(a-c) + '+' + str(b-d) + 'i' # type: ignore
    return [question, answer]
  
  elif questionID == '112':
    num = random.randint(2,12)
    question = 'Solve \(z^2 + ' + str(num*num) + ' = 0\), write your answers in the form \(\pm bi\).' #type: ignore
    answer = '\pm' + str(num) + 'i' #type: ignore
    return[question, answer]
  
  elif questionID == '113':
    a = random.randint(1,6)
    b = random.randint(4,6)
    c = random.randint(1,2)
    question = 'Solve \(' + str(b-c) + 'z^2 + ' + str(b * (a*a)) + ' = -' + str(c) + 'z^2\), write your answers in the form \(\pm bi\).' #type: ignore
    answer = '\pm' + str(a) + 'i' #type: ignore
    return [question, answer]
    
  elif questionID == '114':
    a = random.randint(1, 8)
    b = random.randint(1, 8)
    question = 'Solve the equation \(z^2 + ' + str(2*b) + 'z + ' + str(a**2 + b**2) + ' = 0\), write your answer in the form \(a \pm bi\).' #type: ignore
    answer = '-' + str(b) +'\pm' + str(a) + 'i' #type: ignore
    return [question, answer]
      
  elif questionID == '121':
    a = random.randint(1, 9)
    b = random.randint(2, 8)
    c = random.randint(1, 9)
    d = random.randint(2, 8)
    question = 'Simplify \(('+ str(a) +'+'+ str(b)+ 'i)('+ str(c)+ '+'+ str(d)+ 'i)\), giving your answer in the form \(a \pm bi\). ' #type: ignore
    answer = str(a*c-b*d)+ '+'+ str(b*c+a*d)+ 'i' # type: ignore
    return [question, answer]
  
  elif questionID == '122':
    a = random.randint(3, 7)
    b = random.randint(2, 5)
    question = 'Express \((' + str(a) + '+' + str(b) + 'i)^3\) in the form \(a+bi\), where \(a\) and \(b\) are integers to be found. ' # type: ignore
    answer = str((a**3) - (3*a*(b**2))) + '+' + str((3 * (a**2) * b) - (b**3)) + 'i' # type: ignore
    return [question, answer]
  
  elif questionID == '131':
    a = random.randint(2, 9)
    b = random.randint(2, 7)
    question = 'Find \(z + z\)* for \(z = ' + str(a) + ' + ' + str(b) + 'i\).' # type: ignore
    answer = str(2*a)
    return [question, answer]
      
  elif questionID == '132':
    a = random.randint(2, 9)
    b = random.randint(2, 7)
    question = 'Find \(zz\)* for \(z = ' + str(a) + ' + ' + str(b) + 'i\).' # type: ignore
    answer = str(a**2 + b**2)
    return [question, answer]
      
  elif questionID == '141':
    a = random.randint(1, 4)
    b = random.randint(5, 9)
    question = 'Given that \(' + str(a) + ' + ' + str(b) + 'i\) is one of the roots of a quadratic equation, find the equation giving your answer in the form \(z^2+az+b\).' # type: ignore
    answer = 'z^2-' + str(2*a) + 'z+' + str(a**2  + b**2)
    return [question, answer]

  elif questionID == '142':
    a = random.randint(1, 9)
    b = random.randint(12, 24)
    question = 'The roots of the quadratic equation \(z^2 + ' + str(a) + 'z + ' + str(b) + '\) are \(a\) and \(b\). Find \(a+b\).' # type: ignore
    answer = str(-a)
    return [question, answer]

  elif questionID == '143':
    a = random.randint(1, 9)
    b = random.randint(12, 24)
    question = 'The roots of the quadratic equation \(z^2 + ' + str(a) + 'z + ' + str(b) + '\) are \(a\) and \(b\). Find \(ab\).' # type: ignore
    answer = str(b)
    return [question, answer]

  elif questionID == '151':
    a = random.randint(1, 5)
    b = random.randint(1, 6)
    c = random.randint(2, 6)
    question = '\(g(z) = z^3' + str(-a-2*b) + 'z^2+' + str(2*a*b + b**2 + c**2) + 'z-' + str((b**2)*a + (c**2)*a) + '\). Given that \(z=' + str(a) + '\) is a root of the equation \(g(z) = 0\), find the other two roots in the form \(a\pm bi\).' #type: ignore
    answer = str(b) + '\pm' + str(c) + 'i' #type: ignore
    return [question, answer]
      
  elif questionID == '152':
    a = random.randint(1, 5)
    b = random.randint(1, 7)
    c = random.randint(2, 4)
    question = 'Given that \(' + str(a) + '\) and \(' + str(b) + '\pm' + str(c) + 'i\) are root of the equation \(g(z)=0\), find the cubic \(g(z)\) giving your answer in the form \(z^3+az^2+bz+c\).' #type: ignore
    answer = 'g(z) = z^3' + str(-a-2*b) + 'z^2+' + str(2*a*b + b**2 + c**2) + 'z-' + str((b**2)*a + (c**2)*a)
    return [question, answer]
      
  elif questionID == '153':
    a = random.randint(2, 7)
    b = random.randint(1, 5)
    c = random.randint(2, 6)
    question = '\(g(z) = z^3' + str(-a-2*b) + 'z^2+' + str(2*a*b + b**2 + c**2) + 'z-' + str((b**2)*a + (c**2)*a) + '\). Given that \(' + str(b) + '+' + str(c) + 'i\) and \('+ str(b) + '-' + str(c) + 'i\) are roots of \(g(z) = 0\), find the last root.' # type: ignore
    answer = str(a)
    return [question, answer]
  
  elif questionID == '211':
    a = random.randint(1, 8)
    b = random.randint(2, 8)
    question = '\(z=' + str(a) + '+' + str(b) + 'i\)' + ', find the modulus of \(z\) giving your answer to 1 dp. ' # type: ignore
    answer = str(round((a**2 + b**2)**0.5, 1))
    return [question, answer]

  elif questionID == '212':
    a = random.randint(1, 8)
    b = random.randint(2, 8)
    question = '\(z=' + str(a) + '+' + str(b) + 'i\)' + ', find the argument of \(z\) giving your answer in radians to 3 dp. ' # type: ignore
    answer = str(round(math.atan(b/a), 3))
    return [question, answer]
  
  elif questionID == '213':
    a = random.randint(1, 8)
    b = random.randint(2, 8)
    question = '\(z=' + str(a) + '-' + str(b) + 'i\)' + ', find the argument of \(z\) giving your answer in radians to 3 dp. ' # type: ignore
    answer = str(round(-math.atan(b/a), 3))
    return [question, answer]
  
  elif questionID == '214':
    a = random.randint(1, 8)
    b = random.randint(2, 8)
    question = '\(z=' + str(a) + '-' + str(b) + 'i\)' + ', find the argument of \(z\) giving your answer in radians to 2 dp. ' # type: ignore
    answer = str("%.2f" % round(math.pi - math.atan(b/a), 3))
    return [question, answer]
  
  elif questionID == '221':
    a = random.randint(1, 6)
    b = random.randint(2, 7)
    mod = (a**2 + b**2)**0.5
    arg = math.atan(b/a)
    question = 'Express the complex number \(' + str(a) + '+' + str(b) + 'i\) in the form \(r(cos(\\theta))+isin(\\theta))\). Give the value of \(r\) and \(\\theta\) to 2 dp.' # type: ignore
    answer = str("%.2f" % round(mod, 2)) + '(\cos(' + str("%.2f" % round(arg, 2)) + ')+i\sin(' + str("%.2f" % round(arg, 2)) + '))' # type: ignore
    return[question, answer] 
  
  elif questionID == '222':
    a = random.randint(1, 6)
    b = random.randint(2, 7)
    mod = (a**2 + b**2)**0.5
    arg = math.pi - math.atan(b/a)
    question = 'Express the complex number \(-' + str(a) + '-' + str(b) + 'i\) in the form \(r(cos(\\theta))-isin(\\theta))\). Give the value of \(r\) and \(\\theta\) to 2 dp.' # type: ignore
    answer = str(round(mod, 2)) + '(\cos(' + str(round(arg, 3)) + ')-i\sin(' + str(round(arg, 3)) + '))' # type: ignore
    return[question, answer]
  
  elif questionID == '231':
    a = random.randint(1, 9)
    b = random.randint(2, 9)
    r = random.randint(3, 8)
    question = 'On an argand diagram the point P represents the complex number \(z\). Given that \(|z+' + str(a) + '+' + str(b) + 'i|=' + str(r) + '\), find the cartesian equation for the locus of P.' #type: ignore
    answer = '(x+' + str(a) + ')^2+(x+'+ str(b) + ')^2=' + str(r**2)
    return [question, answer]
  
  elif questionID == '232':
    a = random.randint(1, 9)
    b = random.randint(2, 9)
    r = random.randint(3, 8)
    question = 'On an argand diagram the point P represents the complex number \(z\). Given that \(|z+' + str(a) + '+' + str(b) + 'i|=' + str(r) + '\), find the least possible value of \(|z|\), giving your answer to 2 dp.' #type: ignore
    answer = str('%.2f' % round((((a**2 + b**2)**0.5 - r)**2)**0.5, 2))
    return [question, answer]
  
  elif questionID == '233':
    a = random.randint(1, 5)
    b = random.randint(5, 9)
    question = 'Given that \(|z+' + str(a) + '| = |z+' + str(b) + 'i|\), find the cartesian equation of this locus in the form \(ax+by+c=0\).' #type: ignore
    xcoef = 2*a
    ycoef = 2*b
    nocoef = b**2 -a**2
    xfact = []
    yfact = []
    nofact = []
    for i in range(1, round(xcoef/2,) + 1):
      if xcoef % i == 0:
        xfact.append(i)
    xfact.append(xcoef)
    for i in range(1, round(ycoef/2,) + 1):
      if ycoef % i == 0:
        yfact.append(i)
    yfact.append(ycoef)
    for i in range(1, round(nocoef/2,) + 1):
      if nocoef % i == 0:
        nofact.append(i)
    nofact.append(nocoef)
    hcf = 1
    for i in xfact:
      if i in yfact and nofact:
        hcf = i     
    if nocoef != 0:
      answer = str(round(xcoef/hcf)) + 'x-' + str(round(ycoef/hcf)) + 'y-' + str(round(nocoef/hcf)) + '=0'
    else:
      answer = 'x+y=0'
    answer = answer.replace('1x', 'x')
    answer = answer.replace('1y', 'y')
    return[question, answer]
  
  elif questionID == '311':
    a = random.randint(1, 4)
    b = random.randint(5, 9)
    question = 'Find an expression for \(\sum_{r=1}^{n} ' + str(2*a) + 'r+' + str(b) + '\) in the form \(n(an+b)\).' #type: ignore
    answer = 'n(' + str(a) + 'n+' + str(b+a) + ')'
    return [question, answer]

  elif questionID == '312':
    a = random.randint(1, 5)
    b = random.randint(1, 3)
    c = random.randint(1, 6)
    question = 'Find an expression for \(\sum_{r=1}^{n+' + str(2*a) + '} ' + str(2*b) + 'r+' + str(c) + '\) in the form \(an^2+bn+c\).' #type: ignore
    answer = str(b) + 'n^2+' + str(b*(2*a+1) + c) + 'n+' + str(a*(a+c+1))
    return [question, answer]

  elif questionID == '313':
    a = random.randint(5, 15)
    b = random.randint(20, 40)
    c = random.randint(2, 6)
    d = random.randint(1, 8)
    question = 'Evaluate \(\sum_{r='+ str(a) + '}^{' + str(b) + '} ' + str(c) + 'r+' + str(d) + '\).' # type: ignore
    total = 0
    for i in range(a, b+1):
      total += (c*i+d)
    answer = str(total)
    return[question, answer]

  elif questionID == '321':
    a = random.randint(2, 5)
    b = random.randint(2, 6)
    question = 'Find an expression for \sum_{r=1}^{n} ' + str(a) + 'r^2+' + str(b) + 'r \) in the form \(\\frac{1}{6}n(n+1)(an+b)\).' #type: ignore
    answer = '\\frac16n(n+1)(' + str(2*a + 3*b) + 'n+' + str(a)
    return[question, answer]

  elif questionID == '322':
    a = random.randint(1, 7)
    question = 'Find an expression for \sum_{r=1}^{n=1} r^2(r-' + str(a) + '\) in the form \(\\frac{1}{12}n(n+1)(an^2+bn+c)\).' #type: ignore
    answer = '\\frac{1}{12}n(n+1)(3n^2' + str(3-4*a) + '-' + str(2*a) + ')'
    return[question, answer]
  
  elif questionID == '323':
    a = random.randint(5, 10)
    b = random.randint(12, 20)
    c = random.randint(2, 6)
    d = random.randint(1, 8)
    question = 'Evaluate \(\sum_{r='+ str(a) + '}^{' + str(b) + '} r^2+' + str(c) + 'r+' + str(d) + '\).' # type: ignore
    total = 0
    for i in range(a, b+1):
      total += (i**2+c*i+d)
    answer = str(total)
    return[question, answer]

  elif questionID == '411':
    a = random.randint(2, 6)
    b = random.randint(2, 8)
    c = random.randint(1, 9)
    afact = []
    bfact = []
    for i in range(1, a+1):
      if a%i == 0:
        afact.append(i)
    for i in range(1, b+1):
      if b%i == 0:
        bfact.append(i)
    hcf = 1
    for i in afact:
      if i in bfact:
        hcf = i
    question = '\(\\alpha \) and \(\\beta\) are roots of the quadratic equation \(' + str(a) + 'x^2+' + str(b) + 'x+' + str(c) + '=0\). Without solving the equation, find the value of \(\\alpha +\\beta\).' # type: ignore
    if a == hcf:
      answer = '-' + str(round(b/hcf))
      return[question, answer]
    answer = '-\\frac{' + str(round(b/hcf)) + '}{' + str(round(a/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '412':
    a = random.randint(2, 6)
    b = random.randint(2, 8)
    c = random.randint(1, 9)
    afact = []
    cfact = []
    for i in range(1, a+1):
      if a%i == 0:
        afact.append(i)
    for i in range(1, c+1):
      if c%i == 0:
        cfact.append(i)
    hcf = 1
    for i in afact:
      if i in cfact:
        hcf = i
    question = '\(\\alpha \) and \(\\beta\) are roots of the quadratic equation \(' + str(a) + 'x^2+' + str(b) + 'x+' + str(c) + '=0\). Without solving the equation, find the value of \(\\alpha\\beta\).' # type: ignore
    if a == hcf:
      answer = str(round(c/hcf))
      return[question, answer]
    answer = '\\frac{' + str(round(c/hcf)) + '}{' + str(round(a/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '413':
    a = random.randint(2, 6)
    b = random.randint(2, 8)
    c = random.randint(1, 9)
    bfact = []
    cfact = []
    for i in range(1, b+1):
      if b%i == 0:
        bfact.append(i)
    for i in range(1, c+1):
      if c%i == 0:
        cfact.append(i)
    hcf = 1
    for i in bfact:
      if i in cfact:
        hcf = i
    question = '\(\\alpha \) and \(\\beta\) are roots of the quadratic equation \(' + str(a) + 'x^2+' + str(b) + 'x+' + str(c) + '=0\). Without solving the equation, find the value of \(\\frac{1}{\\alpha}+\\frac{1}{\\beta}\).' # type: ignore
    if c == hcf:
      answer = '-' + str(round(b/hcf))
      return[question, answer]
    answer = '-\\frac{' + str(round(b/hcf)) + '}{' + str(round(c/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '414':
    a = random.randint(2, 6)
    b = random.randint(2, 8)
    c = random.randint(1, 9)
    num = b**2-2*a*c
    numisneg = False
    if num<0:
      numisneg = True
      num = -num
    den = a**2
    numfact = []
    denfact = []
    for i in range(1, num+1):
      if num%i == 0:
        numfact.append(i)
    for i in range(1, den+1):
      if den%i == 0:
        denfact.append(i)
    hcf = 1
    for i in numfact:
      if i in denfact:
        hcf = i
    question = '\(\\alpha \) and \(\\beta\) are roots of the quadratic equation \(' + str(a) + 'x^2+' + str(b) + 'x+' + str(c) + '=0\). Without solving the equation, find the value of \((\\alpha+\\beta)^2\).' # type: ignore
    if num == 0:
      return [question, str(0)]
    if den == hcf:
      if numisneg == True:
        answer = '-' + str(round(num/hcf))
        return[question, answer]
      answer = str(round(num/hcf))
      return [question, answer]
    if numisneg == True:
        answer = '-\\frac{' + str(round(num/hcf)) + '}{' + str(round(den/hcf)) + '}'
        return [question, answer]
    answer = '\\frac{' + str(round(num/hcf)) + '}{' + str(round(den/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '421':
    a = random.randint(2, 6)
    b = random.randint(2, 7)
    c = random.randint(2, 8)
    d = random.randint(1, 9)
    afact = []
    cfact = []
    for i in range(1, a+1):
      if a%i == 0:
        afact.append(i)
    for i in range(1, c+1):
      if c%i == 0:
        cfact.append(i)
    hcf = 1
    for i in afact:
      if i in cfact:
        hcf = i
    question = '\(\\alpha \), \(\\beta\) and \(\gamma\) are roots of the cubic equation \(' + str(a) + 'x^3+' + str(b) + 'x^2+' + str(c) + 'x+' + str(d) + '=0\). Without solving the equation, find the value of \(\\alpha\\beta+\\beta\\gamma +\\gamma\\alpha\).' # type: ignore
    if a == hcf:
      answer = str(round(c/hcf))
      return[question, answer]
    answer = '\\frac{' + str(round(c/hcf)) + '}{' + str(round(a/hcf)) + '}'
    return [question, answer]
    
  elif questionID == '422':
    a = random.randint(2, 6)
    b = random.randint(2, 7)
    c = random.randint(2, 8)
    d = random.randint(1, 9)
    cfact = []
    dfact = []
    for i in range(1, c+1):
      if c%i == 0:
        cfact.append(i)
    for i in range(1, d+1):
      if d%i == 0:
        dfact.append(i)
    hcf = 1
    for i in dfact:
      if i in cfact:
        hcf = i
    question = '\(\\alpha \), \(\\beta\) and \(\gamma\) are roots of the cubic equation \(' + str(a) + 'x^3+' + str(b) + 'x^2+' + str(c) + 'x+' + str(d) + '=0\). Without solving the equation, find the value of \(\\frac{1}{\\alpha}+\\frac{1}{\\beta}+\\frac{1}{\gamma}\).' # type: ignore
    if c == hcf:
      answer = '-' + str(round(d/hcf))
      return[question, answer]
    answer = '-\\frac{' + str(round(d/hcf)) + '}{' + str(round(c/hcf)) + '}'
    return [question, answer]

  elif questionID == '431':
    a = random.randint(2, 5)
    b = random.randint(2, 6)
    c = random.randint(2, 7)
    d = random.randint(2, 8)
    e = random.randint(1, 9)
    afact = []
    cfact = []
    for i in range(1, a+1):
      if a%i == 0:
        afact.append(i)
    for i in range(1, c+1):
      if c%i == 0:
        cfact.append(i)
    hcf = 1
    for i in afact:
      if i in cfact:
        hcf = i
    question = '\(\\alpha \), \(\\beta\), \(\gamma\)  and \(\delta\) are roots of the quartic equation \(' + str(a) + 'x^4+' + str(b) + 'x^3+' + str(c) + 'x^2+' + str(d) + 'x+' + str(e) + '=0\). Without solving the equation, find the value of \(\sum_{}^{}\\alpha\\beta\).' # type: ignore
    if a == hcf:
      answer = str(round(c/hcf))
      return[question, answer]
    answer = '\\frac{' + str(round(c/hcf)) + '}{' + str(round(a/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '432':
    a = random.randint(2, 5)
    b = random.randint(2, 6)
    c = random.randint(2, 7)
    d = random.randint(2, 8)
    e = random.randint(1, 9)
    afact = []
    dfact = []
    for i in range(1, a+1):
      if a%i == 0:
        afact.append(i)
    for i in range(1, d+1):
      if d%i == 0:
        dfact.append(i)
    hcf = 1
    for i in afact:
      if i in dfact:
        hcf = i
    question = '\(\\alpha \), \(\\beta\), \(\gamma\)  and \(\delta\) are roots of the quartic equation \(' + str(a) + 'x^4+' + str(b) + 'x^3+' + str(c) + 'x^2+' + str(d) + 'x+' + str(e) + '=0\). Without solving the equation, find the value of \(\sum_{}^{}\\alpha\\beta\gamma\).' # type: ignore
    if a == hcf:
      answer = '-' + str(round(d/hcf))
      return[question, answer]
    answer = '-\\frac{' + str(round(d/hcf)) + '}{' + str(round(a/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '441':
    b = random.randint(2, 6)
    c = random.randint(2, 7)
    d = random.randint(2, 8)
    e = random.randint(1, 9)
    efact = []
    dfact = []
    for i in range(1, e+1):
      if e%i == 0:
        efact.append(i)
    for i in range(1, d+1):
      if d%i == 0:
        dfact.append(i)
    hcf = 1
    for i in efact:
      if i in dfact:
        hcf = i
    question = 'The roots of the equation \(x^4+' + str(b) + 'x^3+' + str(c) + 'x^2+' + str(d) + 'x+' + str(e) + '=0\) are \(\\alpha\), \(\\beta\), \(\gamma\) and \(\delta\), find the value of \(\\frac{1}{\\alpha}+\\frac{1}{\\beta}+\\frac{1}{\gamma}+\\frac{1}{\delta}\). '# type: ignore
    if e == hcf:
      answer = '-' + str(round(d/hcf))
      return[question, answer]
    answer = '-\\frac{' + str(round(d/hcf)) + '}{' + str(round(e/hcf)) + '}'
    return [question, answer]

  elif questionID == '442':
    a = random.randint(2, 6)
    b = random.randint(2, 8)
    c = random.randint(1, 9)
    num = b**3-3*a*c*b
    numisneg = False
    if num<0:
      numisneg = True
      num = -num
    den = a**3
    numfact = []
    denfact = []
    for i in range(1, num+1):
      if num%i == 0:
        numfact.append(i)
    for i in range(1, den+1):
      if den%i == 0:
        denfact.append(i)
    hcf = 1
    for i in numfact:
      if i in denfact:
        hcf = i
    question = 'The roots of the equation \(' + str(a) + 'x^2+' + str(b) + 'x+' + str(c) + '=0\) are \(\\alpha\)and \(\\beta\), find the value of \(\\alpha^3 + \\beta^3\). '# type: ignore
    if num == 0:
      return[question, str(0)]
    if den == hcf:
      if numisneg == True:
        answer = '-' + str(round(num/hcf))
        return[question, answer]
      answer = str(round(num/hcf))
      return [question, answer]
    if numisneg == True:
        answer = '-\\frac{' + str(round(num/hcf)) + '}{' + str(round(den/hcf)) + '}'
        return [question, answer]
    answer = '\\frac{' + str(round(num/hcf)) + '}{' + str(round(den/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '443':
    a = random.randint(2, 6)
    b = random.randint(2, 7)
    c = random.randint(2, 8)
    d = random.randint(1, 9)
    num = -b**3+3*a*c*b-3*a**2*d
    numisneg = False
    if num<0:
      numisneg = True
      num = -num
    den = a**3
    numfact = []
    denfact = []
    for i in range(1, num+1):
      if num%i == 0:
        numfact.append(i)
    for i in range(1, den+1):
      if den%i == 0:
        denfact.append(i)
    hcf = 1
    for i in numfact:
      if i in denfact:
        hcf = i
    question = 'The roots of the equation \(' + str(a) + 'x^3+' + str(b) + 'x^2+' + str(c) + 'x+' + str(d) + '=0\) are \(\\alpha\), \(\\beta\) and \(\gamma\), find the value of \(\\alpha^3 + \\beta^3 + \gamma^3\). '# type: ignore
    if den == hcf:
      if numisneg == True:
        answer = '-' + str(round(num/hcf))
        return[question, answer]
      answer = str(round(num/hcf))
      return [question, answer]
    if numisneg == True:
        answer = '-\\frac{' + str(round(num/hcf)) + '}{' + str(round(den/hcf)) + '}'
        return [question, answer]
    answer = '\\frac{' + str(round(num/hcf)) + '}{' + str(round(den/hcf)) + '}'
    return [question, answer]
  
  elif questionID == '451':
    a = random.randint(2, 6)
    b = random.randint(2, 7)
    c = random.randint(2, 8)
    d = random.randint(1, 9)
    p = random.randint(2, 4)
    question = 'The quartic equation \(x^4+' + str(a) + 'x^3+' + str(b) + 'x^2+' + str(c) + 'x+' + str(d) + '=0\) has roots \(\\alpha\), \(\\beta\), \(\gamma\) and \(\delta\). Without soloving the equation, find the equation with roots \('+ str(p) + '\\alpha\), \('+ str(p) + '\\beta\), \('+ str(p) + '\gamma\) and \('+ str(p) + '\delta\) in the form \(w^4+aw^3+bw^2+cw+d=0\).' # type: ignore
    answer = 'w^4-' + str(p*a) + 'w^3+' + str(p**2*b) + 'w^2+' + str(p**3*c) + 'w-' + str(p**4*d) + '=0'
    answer = answer.replace('1w', 'w')
    return [question, answer]
  
  elif questionID == '452':
    a = random.randint(2, 6)
    b = random.randint(2, 7)
    c = random.randint(2, 8)
    d = random.randint(1, 9)
    p = random.randint(1, 5)
    A = -(-a+4*p)
    B = b-3*a*p + 6*p**2
    C = -(-c+2*p*b-3*p**2*a+p**3)
    D = d-p*c+p**2*b -p**3*a + p**4
    Asign = '+'
    if A<0:
      Asign = '-'
      A = -A
    Asign = '+'
    if A<0:
      Asign = '-'
      A = -A
    Bsign = '+'
    if B<0:
      Bsign = '-'
      B = -B
    Csign = '+'
    if C<0:
      Csign = '-'
      C = -C
    Dsign = '+'
    if D<0:
      Dsign = '-'
      D = -D
      Dsign = '+'
    question = 'The quartic equation \(x^4+' + str(a) + 'x^3+' + str(b) + 'x^2+' + str(c) + 'x+' + str(d) + '=0\) has roots \(\\alpha\), \(\\beta\), \(\gamma\) and \(\delta\). Without soloving the equation, find the equation with roots \(\\alpha+' + str(p) + '\), \(\\beta+' + str(p) + '\), \(\gamma+' + str(p) + '\) and \(\delta+' + str(p) + '\) in the form \(w^4+aw^3+bw^2+cw+d=0\).' # type: ignore
    answer = 'w^4' + Asign + str(A) + 'w^3' + Bsign + str(B) + 'w^2' + Csign + str(C) + 'w'  + Dsign + str(D) + '=0'
    answer = answer.replace('1w', 'w')
    return [question, answer]
  

app.run(host='0.0.0.0', port=5000, debug = True)


# delete_score_table()
# create_score_table()

# delete_Questionscore_table()
# create_Quesionscore_table()

# delete_table_user()
# create_user_table()


# delete_question_table()
# create_question_table()
# add_question(111)
# add_question(112)
# add_question(113)
# add_question(114)
# add_question(121)
# add_question(122)
# add_question(131)
# add_question(132)
# add_question(141)
# add_question(142)
# add_question(143)
# add_question(151)
# add_question(152)
# add_question(153)
# add_question(211)
# add_question(212)
# add_question(213)
# add_question(221)
# add_question(222)
# add_question(231)
# add_question(232)
# add_question(233)
# add_question(311)
# add_question(312)
# add_question(313)
# add_question(321)
# add_question(322)
# add_question(323)
# add_question(411)
# add_question(412)
# add_question(413)
# add_question(414)
# add_question(421)
# add_question(422)
# add_question(431)
# add_question(432)
# add_question(441)
# add_question(442)
# add_question(443)
# add_question(451)
# add_question(452)


# delete_textbook_table()
# create_textbook_table()
# add_textbook_page(11, '2')
# add_textbook_page(12, '5')
# add_textbook_page(13, '6')
# add_textbook_page(14, '8')
# add_textbook_page(15, '10')
# add_textbook_page(21, '20')
# add_textbook_page(22, '23')
# add_textbook_page(23, '28')
# add_textbook_page(31, '44')
# add_textbook_page(32, '47')
# add_textbook_page(41, '55')
# add_textbook_page(42, '57')
# add_textbook_page(43, '59')
# add_textbook_page(44, '62')
# add_textbook_page(45, '65')


# delete_subtopic_table()
# create_subtopic_table()
# add_subtopic(11, 'Imaginary and complex numbers')
# add_subtopic(12, 'Multiplying complex numbers')
# add_subtopic(13, 'Complex conjugation')
# add_subtopic(14, 'Roots of quadratic equations')
# add_subtopic(15, 'Solving cubic and quartic equations')
# add_subtopic(21, 'Modulus and argument')
# add_subtopic(22, 'Modulus-argument form of complex numbers')
# add_subtopic(23, 'Loci in the Argand diagram')
# add_subtopic(31, 'Sums of natural numbers')
# add_subtopic(32, 'Sums of squares and cubes')
# add_subtopic(41, 'Roots of a quadratic equations')
# add_subtopic(42, 'Roots of a cubic equation')
# add_subtopic(43, 'Roots of a quartic equation')
# add_subtopic(44, 'Expressions relating to the roots of a polynomial')
# add_subtopic(45, 'Linear transformations of roots')


# delete_topic_table()
# create_topic_table()
# add_topic(1, 'Complex numbers')
# add_topic(2, ' Argand diagrams')
# add_topic(3, 'Series')
# add_topic(4, 'Roots of polynomials')


# delete_PMT_table()
# create_PMT_table()
# add_PMT_link(1, 'https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Cheat-Sheets/Ch.1%20Complex%20Numbers.pdf', 'https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Topic-Qs/Set-A/Ch.1%20Complex%20Numbers.pdf')
# add_PMT_link(2,'https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Cheat-Sheets/Ch.2%20Argand%20Diagrams.pdf','https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Topic-Qs/Set-A/Ch.2%20Argand%20Diagrams.pdf')
# add_PMT_link(3,'https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Cheat-Sheets/Ch.3%20Series.pdf','https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Topic-Qs/Set-A/Ch.3%20Series.pdf')
# add_PMT_link(4,'https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Cheat-Sheets/Ch.4%20Roots%20of%20Polynomials.pdf','https://pmt.physicsandmathstutor.com/download/Maths/A-level/Further/Core-Pure/Edexcel/CP1/Topic-Qs/Set-A/Ch.4%20Roots%20of%20Polynomials.pdf')