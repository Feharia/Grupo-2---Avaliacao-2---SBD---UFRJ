reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992125984in,3.6220472441in font "Latin Modern Roman,9.5"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/figuras/b-pontuais.pdf"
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
set xrange [.7:500]
set yrange [.4:5.6]
set ytics ("DRE: Heap" 5, "DRE: B+ primária" 4, "DRE: Hash primário" 3, "CPF: Heap" 2, "CPF: Hash secundário" 1)
set xlabel "Transferências por chave (escala log)"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/pontos-LRU.tsv" using 3:2:4:5 with xerrorbars pt 5 lc rgb "#0072B2" title "LRU", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/pontos-MRU.tsv" using 3:2:4:5 with xerrorbars pt 9 lc rgb "#D55E00" title "MRU"
unset output
