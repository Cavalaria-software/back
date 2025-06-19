# projeto/cavalaria/relatorios/utils.py

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph
from saude.models import Consulta, Vacina, Exame
from treino.models import SessaoTreino
import io
from datetime import datetime

def draw_pdf_report(animal, ano, mes):
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    styles = getSampleStyleSheet()
    style_normal = styles['Normal']
    style_bold = styles['h3']

    # Convertendo ano e mes para int
    ano = int(ano)
    mes = int(mes)
    
    # Título
    p.setFont("Helvetica-Bold", 18)
    month_name = datetime(ano, mes, 1).strftime('%B')
    p.drawCentredString(width / 2.0, height - inch, f"Relatório Mensal - {animal.nome}")
    p.setFont("Helvetica", 12)
    p.drawCentredString(width / 2.0, height - 1.2 * inch, f"Período: {month_name.title()}/{ano}")

    # Coordenada y inicial
    y = height - 2 * inch

    # --- Seção 1: Dados do Animal ---
    p.setFont("Helvetica-Bold", 14)
    p.drawString(inch, y, "1. Ficha do Animal")
    y -= 0.3 * inch
    
    info = [
        f"<b>Nome:</b> {animal.nome}",
        f"<b>Raça:</b> {animal.raca}",
        f"<b>Pelagem:</b> {animal.pelagem}",
        f"<b>Data de Nascimento:</b> {animal.data_nascimento.strftime('%d/%m/%Y')}",
        f"<b>Sexo:</b> {animal.get_sexo_display()}"
    ]
    for line in info:
        para = Paragraph(line, style_normal)
        para.wrapOn(p, width - 2 * inch, y)
        para.drawOn(p, 1.2 * inch, y)
        y -= 0.25 * inch

    y -= 0.5 * inch

    # --- Seção 2: Histórico de Saúde do Mês ---
    p.setFont("Helvetica-Bold", 14)
    p.drawString(inch, y, "2. Saúde no Mês")
    y -= 0.3 * inch
    
    p.setFont("Helvetica-Bold", 12)
    p.drawString(1.2 * inch, y, "Consultas:")
    y -= 0.25 * inch
    consultas = Consulta.objects.filter(animal=animal, data_ocorrencia__year=ano, data_ocorrencia__month=mes)
    if consultas.exists():
        for item in consultas:
            p.drawString(1.4 * inch, y, f"- {item.data_ocorrencia.strftime('%d/%m')}: {item.motivo} (Diag: {item.diagnostico[:40]}...)")
            y -= 0.20 * inch
    else:
        p.drawString(1.4 * inch, y, "- Nenhuma consulta registrada no mês.")
        y -= 0.20 * inch
    
    y -= 0.25 * inch

    p.setFont("Helvetica-Bold", 12)
    p.drawString(1.2 * inch, y, "Vacinas:")
    y -= 0.25 * inch
    vacinas = Vacina.objects.filter(animal=animal, data_ocorrencia__year=ano, data_ocorrencia__month=mes)
    if vacinas.exists():
        for item in vacinas:
            p.drawString(1.4 * inch, y, f"- {item.data_ocorrencia.strftime('%d/%m')}: {item.nome_vacina} ({item.dose})")
            y -= 0.20 * inch
    else:
        p.drawString(1.4 * inch, y, "- Nenhuma vacina aplicada no mês.")
        y -= 0.20 * inch

    y -= 0.5 * inch

    # --- Seção 3: Treinamento do Mês ---
    p.setFont("Helvetica-Bold", 14)
    p.drawString(inch, y, "3. Treinamento no Mês")
    y -= 0.3 * inch
    
    sessoes = SessaoTreino.objects.filter(plano_treino__animal=animal, data_sessao__year=ano, data_sessao__month=mes)
    if sessoes.exists():
        for sessao in sessoes:
            p.drawString(1.2 * inch, y, f"- {sessao.data_sessao.strftime('%d/%m')}: {sessao.tipo_exercicio} ({sessao.duracao_minutos} min)")
            y -= 0.20 * inch
            obs = f"   <i>Observação: {sessao.observacoes_treinador[:80]}...</i>"
            para = Paragraph(obs, style_normal)
            para.wrapOn(p, width - 2.4 * inch, y)
            para.drawOn(p, 1.4 * inch, y)
            y -= 0.3 * inch
    else:
        p.drawString(1.2 * inch, y, "- Nenhuma sessão de treino registrada no mês.")
        y -= 0.25 * inch

    p.showPage()
    p.save()
    buffer.seek(0)
    return buffer