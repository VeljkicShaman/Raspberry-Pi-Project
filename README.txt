Komanda za kompajliranje cpp fajla:
	g++ -o ir_send ir_send.cpp -lpigpio -lrt -lpthread
Pokrece se sa:
	./ir_send <komanda>
Redosled testiranja programa:
	sudo python3 server.py
Pristupite web stranici preko IP-ja koji Vam pise u terminalu nakon sto kompajlirate server.