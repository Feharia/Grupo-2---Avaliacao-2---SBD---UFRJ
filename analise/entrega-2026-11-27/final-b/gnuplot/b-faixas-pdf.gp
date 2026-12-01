reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992125984in,4.1338582677in font "Latin Modern Roman,9.5"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/figuras/b-faixas.pdf"
set datafile separator "\t"
set border 3
set tics nomirror
set decimalsign ","
set grid xtics lc rgb "#dddddd"
set lmargin at screen 0.30
set rmargin at screen 0.97
set tmargin at screen 0.94
set bmargin at screen 0.20
set key at screen 0.5,0.03 center bottom horizontal width 2 samplen 1.2
set pointsize 0.8
set logscale x
set format x "10^{%L}"
set xrange [7:15000]
set yrange [.4:4.6]
set bmargin at screen .26
set key maxrows 3
set ytics ("CR: alvo 1%%" 4, "CR: alvo 50%%" 3, "curso: alvo 1%%" 2, "curso: alvo 50%%" 1)
set xlabel "Transferências por consulta (escala log)"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/faixas-0.tsv" using 2:1 with points pt 5 lc rgb "#0072B2" title "Heap", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/faixas-1.tsv" using 2:1 with points pt 9 lc rgb "#D55E00" title "B+ secundária", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/faixas-2.tsv" using 2:1 with points pt 7 lc rgb "#009E73" title "B+ primária", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/faixas-3.tsv" using 2:1 with points pt 13 lc rgb "#CC79A7" title "Clust. sobre B+", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/faixas-4.tsv" using 2:1 with points pt 11 lc rgb "#555555" title "Clust. sobre Hash"
unset output
