reset
set encoding utf8
set datafile separator "\t"
set terminal svg size 1800,1100 dynamic noenhanced font "DejaVu Sans,13"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/figuras/07_politicas_pareadas.svg"
set border 3
set grid ytics lc rgb "#dddddd"
set tics nomirror
set format y "%g"
set multiplot layout 1,1 margins 0.10,0.98,0.19,0.84 spacing 0.12,0.17 title "LRU × MRU — diferenças nas mesmas repetições" font ",17"
set label 100 "16 de 84 casos com algum delta; 297 pares; identificação em legenda_politicas.csv | SHA d95acc6" at screen 0.015,0.015 front font ",10"
set title "Negativo: MRU transfere menos"
unset logscale y
set yrange [*:*]
set style data boxes
set style fill solid .8
set boxwidth .7
set xtics rotate by -25
unset key
set ylabel "Δ mediano pareado / mediana LRU (%)"
set xzeroaxis
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/politicas-pareadas.tsv" using 0:2:xtic(1) lc rgb "#2678ad"

unset multiplot
unset output
