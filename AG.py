import random

class Individuo:
    """Representa um cromossomo (indivíduo) dentro da população do AG."""
    
    def __init__(self, num_bits, x_min, x_max, cromossomo):
        self.num_bits = num_bits
        self.x_min = x_min
        self.x_max = x_max
        
        # Se não tem um cromossomo, gera um aleatoriamente (População Inicial)
        if cromossomo is None:
            self.cromossomo = [random.randint(0, 1) for _ in range(num_bits)]
        else:
            self.cromossomo = cromossomo
            
        self.x = self._decodificar()
        self.aptidao = 0.0

    def _decodificar(self):
        """Converte o vetor binário para um valor real dentro do intervalo [x_min, x_max]."""
        # Transforma a lista de bits em string e depois em inteiro decimal
        string_binaria = "".join(str(bit) for bit in self.cromossomo)
        valor_decimal = int(string_binaria, 2)
        
        max_decimal = (2 ** self.num_bits) - 1
        x = self.x_min + (valor_decimal / max_decimal) * (self.x_max - self.x_min)
        return x

    def calcular_aptidao(self, funcao_expressao):
        """Calcula o valor da função de aptidão usando o eval()."""
        # A variável 'x' precisa existir no escopo local para o eval() encontrá-la
        x = self.x
        try:
            # Como queremos o MÁXIMO da função, a própria função serve como aptidão
            self.aptidao = eval(funcao_expressao)
        except Exception as e:
            print(f"Erro ao avaliar a função: {e}")
            self.aptidao = float('-inf')
        return self.aptidao

    def __str__(self):
        return f"Cromossomo: {self.cromossomo} | x = {self.x:8.4f} | f(x) = {self.aptidao:8.4f}"


class AlgoritmoGenetico:
    """Gerencia o ciclo de vida da evolução da população."""
    
    def __init__(self, funcao_expressao, x_min, x_max, num_bits,
                 tam_populacao, taxa_crossover, taxa_mutacao, num_geracoes):
        
        self.funcao_expressao = funcao_expressao
        self.x_min = x_min
        self.x_max = x_max
        self.num_bits = num_bits
        self.tam_populacao = tam_populacao
        self.taxa_crossover = taxa_crossover
        self.taxa_mutacao = taxa_mutacao
        self.num_geracoes = num_geracoes
        self.populacao = []

    def inicializar_populacao(self):
        """Cria a população inicial aleatória."""
        self.populacao = [Individuo(self.num_bits, self.x_min, self.x_max, cromossomo= None) for _ in range(self.tam_populacao)]
        for ind in self.populacao:
            ind.calcular_aptidao(self.funcao_expressao)

    def selecao_torneio(self, k=2):
        """Seleciona o melhor indivíduo entre 'k' escolhidos aleatoriamente."""
        competidores = random.sample(self.populacao, k)
        # Retorna o indivíduo com maior aptidão (f(x) mais alto)
        return max(competidores, key=lambda ind: ind.aptidao)

    def crossover(self, pai1, pai2):
        """Aplica o cruzamento de um ponto com base na taxa de crossover."""
        if random.random() < self.taxa_crossover:
            ponto = random.randint(1, self.num_bits - 1)
            filho1_crom = pai1.cromossomo[:ponto] + pai2.cromossomo[ponto:]
            filho2_crom = pai2.cromossomo[:ponto] + pai1.cromossomo[ponto:]
        else:
            # Se não houver crossover, os filhos são cópias exatas dos pais
            filho1_crom = pai1.cromossomo[:]
            filho2_crom = pai2.cromossomo[:]
            
        return (Individuo(self.num_bits, self.x_min, self.x_max, filho1_crom),
                Individuo(self.num_bits, self.x_min, self.x_max, filho2_crom))

    def mutacao(self, individuo):
        """Altera os bits do indivíduo de acordo com a taxa de mutação."""
        cromossomo_mutado = individuo.cromossomo[:]
        mutou = False
        
        for i in range(self.num_bits):
            if random.random() < self.taxa_mutacao:
                # Inverte o bit (0 vira 1, 1 vira 0)
                cromossomo_mutado[i] = 1 - cromossomo_mutado[i]
                mutou = True
                
        if mutou:
            individuo.cromossomo = cromossomo_mutado
            individuo.x = individuo._decodificar() # Atualiza o x real decodificado

    def executar(self):
        """Executa o laço principal do Algoritmo Genético."""
        self.inicializar_populacao()
        
        print(f"=== População Inicial ({self.tam_populacao} indivíduos) ===")
        for ind in self.populacao:
            print(ind)
            
        for geracao in range(1, self.num_geracoes + 1):
            nova_populacao = []
            
            # Gera a nova geração
            while len(nova_populacao) < self.tam_populacao:
                pai1 = self.selecao_torneio()
                pai2 = self.selecao_torneio()
                
                filho1, filho2 = self.crossover(pai1, pai2)
                
                self.mutacao(filho1)
                self.mutacao(filho2)
                
                filho1.calcular_aptidao(self.funcao_expressao)
                filho2.calcular_aptidao(self.funcao_expressao)
                
                nova_populacao.append(filho1)
                if len(nova_populacao) < self.tam_populacao:
                    nova_populacao.append(filho2)
            
            self.populacao = nova_populacao
            
            melhor_geracao = max(self.populacao, key=lambda ind: ind.aptidao)
            print(f"Geração {geracao:02d} | Melhor: x = {melhor_geracao.x:8.4f} -> f(x) = {melhor_geracao.aptidao:8.4f}")
            
        # Resultado Final
        melhor_final = max(self.populacao, key=lambda ind: ind.aptidao)
        print("\n=================== RESULTADO FINAL ===================")
        print(f"Melhor x aproximado: {melhor_final.x:.5f}")
        print(f"Valor Máximo de f(x): {melhor_final.aptidao:.5f}")
        print(f"Cromossomo correspondente: {melhor_final.cromossomo}")
        return melhor_final


# --- Bloco de Teste ---
if __name__ == "__main__":

    funcao_alvo = "x**2 - 3*x + 4" 
    
    ag = AlgoritmoGenetico(
        funcao_expressao=funcao_alvo,
        x_min=-10,
        x_max=10,
        num_bits=10,         
        tam_populacao=4,     
        taxa_crossover=0.70, 
        taxa_mutacao=0.01,  
        num_geracoes=5       
    )
    
    ag.executar()