reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992125984in,3.5039370079in font "Latin Modern Roman,9.5"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/figuras/b-ocupacao.pdf"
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
set xrange [0:1150]
set yrange [.4:5.6]
set ytics ("Heap" 5, "B+ por DRE" 4, "B+ por curso" 3, "Hash por DRE" 2, "Hash por curso" 1)
set xlabel "Blocos lógicos do conjunto de arquivos"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/ocupacao-antes.tsv" using 3:2 with points pt 5 lc rgb "#0072B2" title "Antes", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/ocupacao-depois.tsv" using 3:2 with points pt 9 lc rgb "#D55E00" title "Depois"
unset output
