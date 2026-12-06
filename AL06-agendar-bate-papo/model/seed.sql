-- Dados de exemplo da AL.06. Os horários são criados a partir da data em que o banco é gerado,
-- para estarem sempre no futuro.
-- mesmos alunos e empresas (ids e nomes) do seed.sql da pasta RE02
INSERT INTO aluno (id_aluno, nome, curso) VALUES (1,'Ana Souza','Ciência da Computação'),(2,'Bruno Lima','Engenharia de Computação');

INSERT INTO empresa (id_empresa, nome) VALUES (1,'TechNova'),(2,'Mecânica Brasil'),(3,'DataLab');

-- um estande por empresa (mesmo id)
INSERT INTO estande (id_estande, id_empresa, publicado) VALUES (1,1,1),(2,2,1),(3,3,1);

-- TechNova: 3 horários livres e 1 já reservado (não aparece na lista)
-- Mecânica Brasil: 2 horários livres
-- DataLab: nenhum horário (mostra "Não há horários disponíveis no momento")
INSERT INTO horario (id_horario, id_estande, data_hora_inicio, duracao_min, reservado) VALUES
 (1,1,strftime('%Y-%m-%dT%H:%M:%S','now','localtime','+1 day','start of day','+10 hours'),15,0),
 (2,1,strftime('%Y-%m-%dT%H:%M:%S','now','localtime','+1 day','start of day','+10 hours','+15 minutes'),15,0),
 (3,1,strftime('%Y-%m-%dT%H:%M:%S','now','localtime','+1 day','start of day','+14 hours'),15,1),
 (4,1,strftime('%Y-%m-%dT%H:%M:%S','now','localtime','+2 days','start of day','+9 hours'),15,0),
 (5,2,strftime('%Y-%m-%dT%H:%M:%S','now','localtime','+1 day','start of day','+11 hours'),20,0),
 (6,2,strftime('%Y-%m-%dT%H:%M:%S','now','localtime','+1 day','start of day','+16 hours'),20,0);

-- Ana já tem a TechNova como contato porque enviou currículo (AL.04)
INSERT INTO contato (id_aluno, id_empresa, tipos_relacao, data_registro, data_ultima_interacao, anotacao) VALUES
 (1,1,'CURRICULO',strftime('%Y-%m-%dT%H:%M:%S','now','localtime','-2 days'),strftime('%Y-%m-%dT%H:%M:%S','now','localtime','-2 days'),'');
