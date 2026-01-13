from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget,  QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QMessageBox, QRadioButton,QGroupBox,QButtonGroup
from random import shuffle
class question():
    def __init__ (self,question,right_answer,wrong1,wrong2,wrong3):
        self.question =question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
questions_list=[]
questions_list.append(question("Кто из них человек?","синдзи","рей","серийная ева","каору"))
questions_list.append(question("Что сказал гендо рицуке перед тем как убить её?","я тебя люблю","ты была полезна","мне жаль","прости"))
questions_list.append(question("Как называется организация, которая управляет Евангелионами?","NERV","SEELE","GEHIRN","WILLE"))
questions_list.append(question("Какой ангел атаковал Токио-3 в первой серии?","Сакиил","Сахакиил","Рамиил","Сахалфим"))
questions_list.append(question("Какой эксперимент проводила GEHIRN до создания NERV, который привёл к появлению Реи Аянами?","Проект «Инструментальность»","Проект «Адам»","Проект «Ева»","Проект «Ковчег»"))
questions_list.append(question("Какой Ангел был «зародышем» в теле Каору Нагисы?","Табурис","Адамов","Лилит","Араэлис"))
questions_list.append(question("Что символизирует яблоко в открывающей заставке сериала?","Плод с Древа Познания","Грехопадение человечества","Символ NERV","Оружие против Ангелов"))
questions_list.append(question("Почему Ева-01 пробуждается и действует самостоятельно без пилота в финальных битвах?","В ней заключён дух Юи Икари","Её контролирует SEELE","Это сбой системы синхронизации","Вмешивается Каору"))
questions_list.append(question("Какой настоящий смысл «Инструментальности» по замыслу SEELE?","Объединить души людей в единое сознание без индивидуальности","Уничтожить всех Ангелов","Воскресить Адама","Дать человечеству силу Ангелов"))
questions_list.append(question("Какой музыкальный инструмент играет важную роль в характеристике Синдзи?", "Виолончель", "Скрипка", "Фортепиано", "Флейта"))
questions_list.append(question("Какой реальный психологический термин использован для описания состояния пилотов Евы?", "Гештальт", "Депривация", "Когнитивный диссонанс", "Амбивалентность"))
questions_list.append(question("Какой тип вооружения использует Ева-00 в первых битвах?", "Снайперская винтовка", "Прогрессивный нож", "Плечевая пушка", "Тепловой топор"))
questions_list.append(question("Как называется корабль, на котором прибывает Аска?", "Over the Rainbow", "Blue Noah", "White Base", "Red Comet"))
questions_list.append(question("Какой химический элемент является основой LCL?", "Калий", "Натрий", "Литий", "Кальций"))
questions_list.append(question("Какой тип двигателя используется в Евах?", "Биологический", "Ядерный", "Электрический", "Термоядерный"))
questions_list.append(question("Как называется тест на синхронизацию с Евой?", "Тест на совместимость", "Психометрический тест", "Нейронный сканинг", "Ментальный мост"))
questions_list.append(question("Какой цвет глаз у Реи Аянами?", "Красный", "Синий", "Зеленый", "Фиолетовый"))
questions_list.append(question("Какой предмет всегда носит с собой Гэндо Икари?", "Очки", "Часы", "Кольцо", "Зажигалка"))
questions_list.append(question("Как называется явление, когда Ева теряет контроль и атакует без приказа?", "Берсерк-режим", "Автономный режим", "Экстренная активация", "Катастрофический сбой"))
questions_list.append(question("Какой тип брони использует Ева-02 в The End of Evangelion?", "Броня Type-B", "Броня Type-D", "Броня Type-F", "Броня Type-Zero"))
questions_list.append(question("Какой напиток предпочитает Ритсуко Акаги?", "Кофе", "Чай", "Виски", "Вода"))
questions_list.append(question("Как называется компьютерная система в штаб-квартире NERV?", "MELCHIOR", "BALTHASAR", "CASPER", "ISD"))
questions_list.append(question("Какой тип ангела был Материализованным?", "Араэлис", "Ирул", "Леилим", "Сандалфон"))
questions_list.append(question("Какой цвет униформы у технического персонала NERV?", "Голубой", "Белый", "Красный", "Черный"))
questions_list.append(question("Как называется явление, когда пилот теряет связь с Евой?", "Дисинхронизация", "Разъединение", "Откат", "Блокировка"))
questions_list.append(question("Какой тип оружия использует Ева-01 против 14-го ангела?", "Копье Лонгиния", "N² мина", "Прогрессивный топор", "Плечевая пушка"))
questions_list.append(question("Какой психологический защитный механизм часто демонстрирует Синдзи?", "Бегство", "Агрессия", "Проекция", "Сублимация"))
questions_list.append(question("Как называется подземный город под Токио-3?", "GeoFront", "Undercity", "MegaloBox", "Deep Tokyo"))
questions_list.append(question("Какой тип энергии используют Евы для активации?", "Энергия S²", "Ядерная энергия", "Электричество", "Термальная энергия"))
questions_list.append(question("Какое философское понятие из работ Карла Юнга напрямую связано с механизмом 'Инструментальности' в контексте растворения индивидуального сознания?", "Коллективное бессознательное", "Архетип Тени", "Персона", "Индивидуация"))
questions_list.append(question("Какой конкретный каббалистический сефирот соответствует роли Лилит в системе 'Древа Жизни' по замыслу Анно?", "Бина", "Хокма", "Гебура", "Малхут"))
shuffle(questions_list)
questions_list.append(question("тест был завершён","да","нет","нет","нет"))



app = QApplication([])
main_win = QWidget()
main_win.finaly = False
main_win.setWindowTitle("Memory Card")
main_win.resize(400,200)
info_text = QLabel("Кто из них человек?")
answer = QPushButton("Ответить")
button1 = QRadioButton("рей")
button2 = QRadioButton("серийная ева")
button3 = QRadioButton("синдзи")
button4 = QRadioButton("каору")
group = QGroupBox("варианты ответов")
group.setStyleSheet("""QGroupBox {
    background-color:#DCDCDC
}""")
main_win.cur_question = -1
groupButton = QButtonGroup()
groupButton.addButton(button1)
groupButton.addButton(button2)
groupButton.addButton(button3)
groupButton.addButton(button4)
main_win.total = 0
main_win.score = 0
layout1 = QVBoxLayout()
layout2M = QVBoxLayout()
layout3 = QVBoxLayout()
layout11 = QHBoxLayout()
layout22 = QHBoxLayout()
layout33 = QHBoxLayout()
layout1.addWidget(button1,alignment =Qt.AlignCenter)
layout1.addWidget(button2,alignment =Qt.AlignCenter)
layout3.addWidget(button3,alignment =Qt.AlignCenter)
layout3.addWidget(button4,alignment =Qt.AlignCenter)
layout11.addWidget(info_text,alignment =Qt.AlignCenter)
layout33.addWidget(answer,alignment =Qt.AlignCenter)
layout2M.addLayout(layout11)
layout22.addLayout(layout1)
layout22.addLayout(layout3)
group.setLayout(layout22)
layout2M.addWidget(group)
layout2M.setSpacing(30)

main_win.setLayout(layout2M)
layout33.addWidget(answer,stretch = 3, alignment = Qt.AlignVCenter)
layout33.addStretch(30)
result_group = QGroupBox("Результаты теста")
layout_RESULT = QVBoxLayout()
answerF = QLabel("ваш результат ответа:")
answerW = QLabel("правильный результат ответа:")
statistic = QLabel("статистика:")
layout_RESULT.addWidget(answerF,alignment =Qt.AlignCenter)
layout_RESULT.addWidget(answerW,alignment =Qt.AlignCenter)
layout_RESULT.addWidget(statistic,alignment =Qt.AlignCenter)


result_group.setLayout(layout_RESULT)
layout2M.addWidget(result_group)
result_group.hide()
layout2M.addLayout(layout33)
def show_result():
    group.hide()
    result_group.show()
    answer.setText("Следующий вопрос")






def show_question():
    group.show()
    result_group.hide()
    answer.setText("Ответить")
    groupButton.setExclusive(False)
    button1.setChecked(False)
    button2.setChecked(False)
    button3.setChecked(False)
    button4.setChecked(False)
    groupButton.setExclusive(True)
def start_test():
    if answer.text() == "Ответить":
        check_answer()
    elif answer.text() == "Следующий вопрос":
        next_question()
answer.clicked.connect(start_test)
button_list = [button1,button2,button3,button4]
def ask(q:question):
    if main_win.finaly == True:
        print(1)
    else:
        shuffle(button_list)
        button_list[0].setText(q.right_answer)
        button_list[1].setText(q.wrong1)
        button_list[2].setText(q.wrong2)
        button_list[3].setText(q.wrong3)
        info_text.setText(q.question)
        answerW.setText(q.right_answer)
        show_question()
    
    

def check_answer():
    if button_list[0].isChecked():
        main_win.score += 1
        show_correct("правильно")
        
    else:
        if button_list[1].isChecked() or button_list[2].isChecked() or button_list[3].isChecked():
            show_correct("неправильно")
def show_correct(res):
    answerF.setText(res)
    statistic.setText(f"ваш результат: \nвсего вопросов: {main_win.total}\nправильных ответов: {main_win.score}\nрезультативность: {(main_win.score / main_win.total)*100}%")
    show_result()
def next_question():
    main_win.cur_question += 1
    if main_win.cur_question > len(questions_list):
       main_win.cur_question = 0
    q = questions_list[main_win.cur_question]
    main_win.total += 1
    ask(q)
    

next_question()




main_win.show()
app.exec_()