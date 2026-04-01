import pulp

SEP = "=" * 62

def mostrar(prob, variaveis, rotulos, unidade="unid.", tipo="Lucro máx."):
    status = pulp.LpStatus[prob.status]
    print(f"  Status: {status}")
    if prob.status == 1:
        for v, r in zip(variaveis, rotulos):
            print(f"  {r} = {pulp.value(v):.2f} {unidade}")
        fo = pulp.value(prob.objective)
        print(f"  {tipo} = R$ {fo:.2f}")

print(SEP)
print("PROBLEMA 1 – Confeitaria de Doces")
print(SEP)
prob1 = pulp.LpProblem("Confeitaria_Doces", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_chocolate", lowBound=0)
x2 = pulp.LpVariable("x2_baunilha",  lowBound=0)
prob1 += 20*x1 + 15*x2, "Lucro_total"
prob1 += 2*x1 +   x2 <= 20, "Farinha_kg"
prob1 += 3*x1 + 3*x2 <= 36, "Ovos_unid"
prob1 +=   x1 + 2*x2 <= 16, "Tempo_horas"
prob1.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob1, [x1,x2], ["x1 (chocolate)", "x2 (baunilha)"], "bolos")

print(SEP)
print("PROBLEMA 2 – Marcenaria Artesanal")
print(SEP)
prob2 = pulp.LpProblem("Marcenaria_Artesanal", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_mesas",    lowBound=0)
x2 = pulp.LpVariable("x2_cadeiras", lowBound=0)
prob2 += 50*x1 + 30*x2, "Lucro_total"
prob2 += 5*x1 + 2*x2 <= 100, "Madeira_m2"
prob2 += 4*x1 + 2*x2 <=  60, "Mao_de_obra_h"
prob2 +=   x1 +   x2 <=  25, "Verniz_litros"
prob2.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob2, [x1,x2], ["x1 (mesas)", "x2 (cadeiras)"])

print(SEP)
print("PROBLEMA 3 – Fábrica de Brinquedos")
print(SEP)
prob3 = pulp.LpProblem("Fabrica_Brinquedos", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_carrinhos", lowBound=0)
x2 = pulp.LpVariable("x2_bonecas",   lowBound=0)
prob3 += 12*x1 + 10*x2, "Lucro_total"
prob3 += 3*x1 + 2*x2 <= 60, "Plastico_kg"
prob3 += 2*x1 +   x2 <= 40, "Montagem_min"
prob3 +=   x1 +   x2 <= 30, "Pintura_min"
prob3.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob3, [x1,x2], ["x1 (carrinhos)", "x2 (bonecas)"])

print(SEP)
print("PROBLEMA 4 – Oficina de Bicicletas")
print(SEP)
prob4 = pulp.LpProblem("Oficina_Bicicletas", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_montanha", lowBound=0)
x2 = pulp.LpVariable("x2_passeio",  lowBound=0)
prob4 += 80*x1 + 60*x2, "Lucro_total"
prob4 += 2*x1 +   x2 <= 20, "Engrenagens_kits"
prob4 += 3*x1 + 3*x2 <= 45, "Jornada_horas"
prob4 +=   x1 +   x2 <= 12, "Espaco_m2"
prob4.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob4, [x1,x2], ["x1 (montanha)", "x2 (passeio)"], "bicicletas")

print(SEP)
print("PROBLEMA 5 – Produção de Sucos Naturais")
print(SEP)
prob5 = pulp.LpProblem("Sucos_Naturais", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_laranja",  lowBound=0)
x2 = pulp.LpVariable("x2_melancia", lowBound=0)
prob5 +=  8*x1 +  6*x2, "Receita_total"
prob5 += 10*x1 +  2*x2 <= 100, "Frutas_unid"
prob5 +=  5*x1 + 10*x2 <= 120, "Tempo_preparo_min"
prob5 +=    x1 +    x2 <=  20, "Armazenamento_L"
prob5.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob5, [x1,x2], ["x1 (laranja)", "x2 (melancia)"], "litros", "Receita máx.")

print(SEP)
print("PROBLEMA 6 – Fábrica de Tintas Residenciais")
print(SEP)
prob6 = pulp.LpProblem("Tintas_Residenciais", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_fachada",  lowBound=0)
x2 = pulp.LpVariable("x2_interior", lowBound=0)
prob6 += 10*x1 + 8*x2, "Lucro_total"
prob6 += 6*x1 + 4*x2 <= 24, "Pigmento_M1_kg"
prob6 +=   x1 + 2*x2 <=  6, "Solvente_M2_L"
prob6 += -x1  +   x2 <=  1, "Demanda_relativa"
prob6 +=          x2 <=  2, "Demanda_max_interior"
prob6 +=   x1 +   x2 <=  5, "Producao_total_max"
prob6.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob6, [x1,x2], ["x1 (fachada)", "x2 (interior)"], "galões")

print(SEP)
print("PROBLEMA 7 – Confecção de Uniformes Esportivos")
print(SEP)
prob7 = pulp.LpProblem("Uniformes_Esportivos", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_futebol",  lowBound=0)
x2 = pulp.LpVariable("x2_basquete", lowBound=0)
prob7 += 40*x1 + 30*x2, "Lucro_total"
prob7 += 3*x1 + 2*x2 <= 30, "Corte_horas"
prob7 += 2*x1 + 3*x2 <= 24, "Costura_horas"
prob7 +=   x1         >=  2, "Contrato_minimo"
prob7 +=   x1 +   x2 <= 10, "Sindicato_total"
prob7 +=          x2 <=  6, "Elasticos_estoque"
prob7.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob7, [x1,x2], ["x1 (futebol)", "x2 (basquete)"], "kits")

print(SEP)
print("PROBLEMA 8 – Produção de Dispositivos Eletrônicos")
print(SEP)
prob8 = pulp.LpProblem("Dispositivos_Eletronicos", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_tablets",     lowBound=0)
x2 = pulp.LpVariable("x2_smartphones", lowBound=0)
prob8 += 100*x1 + 120*x2, "Lucro_total"
prob8 += 4*x1 + 2*x2 <= 40, "Montagem_horas"
prob8 +=   x1 + 2*x2 <= 16, "Qualidade_horas"
prob8 +=          x2 <= 2*x1, "Diversidade_cat"
prob8 +=   x1         <=  8, "Contrato_telas"
prob8 +=   x1 +   x2 >=  5, "Minimo_frete"
prob8.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob8, [x1,x2], ["x1 (tablets)", "x2 (smartphones)"])

print(SEP)
print("PROBLEMA 9 – Mix de Produção de Móveis Modulados")
print(SEP)
prob9 = pulp.LpProblem("Moveis_Modulados", pulp.LpMaximize)
x1 = pulp.LpVariable("x1_armarios",   lowBound=0)
x2 = pulp.LpVariable("x2_estantes",   lowBound=0)
x3 = pulp.LpVariable("x3_gaveteiros", lowBound=0)
prob9 += 150*x1 + 100*x2 + 80*x3, "Lucro_total"
prob9 += 10*x1 + 5*x2 + 4*x3 <= 200, "MDF_m2"
prob9 +=  6*x1 + 3*x2 + 2*x3 <= 120, "Montagem_horas"
prob9 +=    x1               >=   5, "Min_armarios"
prob9 +=           x2        >=   5, "Min_estantes"
prob9 +=                  x3 >=   5, "Min_gaveteiros"
prob9 +=    x1               <=  15, "Demanda_armarios"
prob9 +=           x2 +   x3 <=  30, "Logistica_caminhao"
prob9.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob9, [x1,x2,x3], ["x1 (armários)", "x2 (estantes)", "x3 (gaveteiros)"])

print(SEP)
print("PROBLEMA 10 – Otimização de Dieta para Gado de Corte")
print(SEP)
prob10 = pulp.LpProblem("Dieta_Gado_Corte", pulp.LpMinimize)
x1 = pulp.LpVariable("x1_milho",      lowBound=0)
x2 = pulp.LpVariable("x2_soja",       lowBound=0)
x3 = pulp.LpVariable("x3_suplemento", lowBound=0)
prob10 +=  2*x1 +  5*x2 + 12*x3, "Custo_total"
prob10 +=  5*x1 + 20*x2 + 10*x3 >= 400, "Proteina_unid"
prob10 += 30*x1 + 10*x2 +  5*x3 >= 600, "Energia_unid"
prob10 +=    x1 +    x2 +    x3 <= 100, "Peso_total_kg"
prob10 += -0.1*x1 - 0.1*x2 + 0.9*x3 <=  0, "Toxicidade_supl"
prob10 +=    -x1 +  2*x2            <=  0, "Palatabilidade"
prob10.solve(pulp.PULP_CBC_CMD(msg=0))
mostrar(prob10, [x1,x2,x3], ["x1 (milho)", "x2 (soja)", "x3 (suplemento)"], "kg", "Custo mín.")

print(SEP)
print("Todos os 10 problemas resolvidos com sucesso!")
print(SEP)
