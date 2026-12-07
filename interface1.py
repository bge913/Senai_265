class cafeteira:
    def prepara_cafe(self):
        self._aquecer_agua()
        self._moer_graos()
        self._extrair_pressao()
        return "Café expresso pronto!"

    def _aquecer_agua(self):
        pass # Controle t[ermico a 92°C
    
    def _moer_graos(self):
        pass # Motor a 1200 RPM

    def _extrair_pressao(self):
        pass # Bomba a 9 bar

maquina = cafeteira()
print(maquina.prepara_cafe())