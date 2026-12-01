reset
set encoding utf8
set datafile separator "\t"
set terminal svg size 1800,1100 dynamic noenhanced font "DejaVu Sans,13"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/figuras/09_erros_estimativa.svg"
set border 3
set grid ytics lc rgb "#dddddd"
set tics nomirror
set format y "%g"
set multiplot layout 1,1 margins 0.10,0.98,0.19,0.84 spacing 0.12,0.17 title "Maiores desvios do modelo — casos para discutir" font ",17"
set label 100 "Negativo: subestimação; casos e parâmetros em legenda_erros.csv; sem ajuste das fórmulas | SHA d95acc6" at screen 0.015,0.015 front font ",10"
set title "Erro = 100 × (estimado − medido) / medido"
unset logscale xy
set autoscale x
set yrange [*:*]
set xtics norotate
unset xlabel
set ylabel "Erro (%)"
unset key
set style fill solid .8
set boxwidth .7
set xzeroaxis
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/maiores-erros.tsv" using 0:2:xtic(1) with boxes lc rgb "#e09025"

unset multiplot
unset output
