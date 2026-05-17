from flask import Flask, render_template, request
from datetime import datetime, timedelta
import holidays

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    resultado = None
    if request.method == 'POST':
        total_entregue = int(request.form.get('total_entregue'))
        qtd_dia = int(request.form.get('qtd_dia'))
        
        # Calcula a duração
        dias_duracao = total_entregue // qtd_dia
        data_retorno = datetime.now() + timedelta(days=dias_duracao)
        
        # Nome dos dias da semana
        dias_semana = ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"]
        dia_nome = dias_semana[data_retorno.weekday()]
        
        # Busca feriados no Brasil
        feriados_br = holidays.Brazil()
        nome_feriado = feriados_br.get(data_retorno)

        resultado = {
            'total': total_entregue,
            'por_dia': qtd_dia,
            'dias': dias_duracao,
            'data': data_retorno.strftime('%d/%m/%Y'),
            'dia_semana': dia_nome,
            'feriado': nome_feriado
        }
    return render_template('index.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
