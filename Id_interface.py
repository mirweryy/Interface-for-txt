#интерфейс для обращеник к файлу
class Id_interface:
    #данные с файла
    data = []
    #конструктор
    def __init__(self, name = "test.txt"):
        self.name = name
        #чтение данных с файла при обращении
        file = open(self.name, "r")
        for i in file.readlines():
            self.data.append(i[:-1])
        file.close()

    #создание нового файла для записи
    def create_new_file(self, new_name):
        #открытие старого файла на запись для сохранеиния данных
        file = open(self.name, "w")
        for i in self.data:
           file.write(f"{i}\n")
        file.close()
        #имя нового файла для обращения
        self.name = new_name
        self.data = []

    #добавление элемента, если его нет в файле
    def add_element(self, id, money):
        for i in self.data:
            file_id, money_id = i.split(":")
            if (file_id == str(id)):
                return 0
        self.data.append(f"{id}:{money}")
        file = open(self.name, "a+")
        file.write(f"{self.data[-1]}\n")
        file.close()
        print(self.data)

    #обращение по if для получения money
    def get_money_id(self, id):
        for i in self.data:
            file_id, money_id = i.split(":")
            if (file_id == str(id)):
                return money_id
        return "Нет такого пользователя"

    #обновить информацию о money по id
    def new_money_id(self, id, money):
        for inx, i in enumerate(self.data):
            file_id, money_id = i.split(":")
            if (file_id == str(id)):
                self.data[inx] = f"{file_id}:{money}"
                file = open(self.name, "w")
                for i in self.data:
                    file.write(f"{i}\n")
                file.close()
                return 0
        return "Нет такого пользователя"

    #удалить элемент по id
    def delete_element(self, id):
        for inx, i in enumerate(self.data):
            file_id, money_id = i.split(":")
            if (file_id == str(id)):
                self.data.pop(inx)
                file = open(self.name, "w")
                for i in self.data:
                    file.write(f"{i}\n")
                file.close()
                return 0
        return "Нет такого пользователя"
