reset
set encoding utf8
set datafile separator "\t"
set terminal svg size 1800,1100 dynamic noenhanced font "DejaVu Sans,13"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/figuras/10_ocupacao.svg"
set border 3
set grid ytics lc rgb "#dddddd"
set tics nomirror
set format y "%g"
set multiplot layout 1,1 margins 0.10,0.98,0.19,0.84 spacing 0.12,0.17 title "Ocupação das organizações primárias de Aluno" font ",17"
set label 100 "Não inclui índices secundários; todas as 31 estruturas estão na tabela de ocupação; não mede bytes físicos do SSD | SHA d95acc6" at screen 0.015,0.015 front font ",10"
set title "Usados + livres reservados = total do arquivo"
unset logscale y
set yrange [0:*]
set autoscale x
set style data histograms
set style histogram clustered gap 1
set style fill solid 0.85 border -1
set boxwidth 0.85
set offsets graph 0,graph 0,graph .15,graph 0
set xtics rotate by -12
set key inside top left horizontal
set ylabel "Blocos do arquivo (comprimento lógico)"
set style histogram rowstacked
set xtics rotate by -25
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/ocupacao-primarias.tsv" using 2:xtic(1) title columnhead(2) lc rgb "#2678ad", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/ocupacao-primarias.tsv" using 3:xtic(1) title columnhead(3) lc rgb "#e09025"

unset multiplot
unset output
