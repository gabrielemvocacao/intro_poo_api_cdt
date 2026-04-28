class celular:
    def init_(self,marca, modelo):
        self.marca, self.modelo = marca, modelo

        def verificar_status(self):
            try:
                entrada=input(f"bateria do{self.modelo}:")
                nivel = float(entrada)
                if nivel <0 or nivel > 100:
                    print(Valor inválido. Digite de 0 a 100.)
                elif nivel < 15:
                    print(f"⚠️Bateria em {nivel}%. Carregue já.")
                elif nivel > 85:
                    print(f"✔Bateria em {nivel}%. Carga Excelente.")
                
                else:
                    print(f"📱Bateria em {nivel}%. Status normal.")
                except ValueError:
                print("Erro:Digite apenas números.")

                cel=Celular("Samsung", "S24")
                cel.verificar_status()