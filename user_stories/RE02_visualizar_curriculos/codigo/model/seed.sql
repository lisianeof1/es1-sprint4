-- Dados de exemplo para a demo (carregados só se o banco estiver vazio).
INSERT INTO empresa VALUES (1,'TechNova'),(2,'Mecânica Brasil');
INSERT INTO representante VALUES (1,'Marina Alves',1),(2,'Paulo Reis',2);
INSERT INTO vaga VALUES
 (1,1,'Desenvolvedor(a) Backend','Python,SQL,Flask,Git'),
 (2,1,'Analista de Dados','Python,Pandas,Estatística,SQL'),
 (3,2,'Estágio em Projetos Mecânicos','SolidWorks,AutoCAD');
INSERT INTO aluno VALUES
 (1,'Ana Souza','Ciência da Computação','Python,SQL,Flask,Git','Backend,Dados','Python (hard),Comunicação (soft)','API de biblioteca,Dashboard de vendas'),
 (2,'Bruno Lima','Engenharia de Computação','C,Python,Linux,Git','Embarcados,Backend','C (hard),Trabalho em equipe (soft)','Controlador de estufa com Arduino'),
 (3,'Carla Mendes','Estatística','Python,Pandas,Estatística,R','Dados','Pandas (hard),Pensamento crítico (soft)','Análise de evasão escolar,Previsão de demanda'),
 (4,'Diego Rocha','Engenharia Mecânica','SolidWorks,AutoCAD','Projetos','SolidWorks (hard),Liderança (soft)','Suspensão para Baja'),
 (5,'Eduarda Nunes','Sistemas de Informação','JavaScript,React,SQL','Frontend','React (hard),Criatividade (soft)','Portal de eventos');
-- Só a TechNova recebeu currículos: o representante 2 (Mecânica Brasil) mostra o fluxo "sem candidatos".
INSERT INTO curriculo VALUES
 (1,1,1,'ana_souza.pdf','2026-11-20T10:15:00'),(2,2,1,'bruno_lima.pdf','2026-11-20T11:40:00'),
 (3,3,1,'carla_mendes.pdf','2026-11-21T09:05:00'),(4,4,1,'diego_rocha.pdf','2026-11-21T14:30:00'),
 (5,5,1,'eduarda_nunes.pdf','2026-11-22T08:50:00');
