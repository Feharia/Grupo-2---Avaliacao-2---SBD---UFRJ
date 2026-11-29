reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992125984in,3.5826771654in font "Latin Modern Roman,9.5"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/figuras/b-juncao-pg.pdf"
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
set xrange [500:3000]
set yrange [.4:6.6]
set ytics ("Heap/Heap" 6, "B+/Heap" 5, "B+/B+" 4, "Hash/Hash" 3, "B+/sec. B+" 2, "sec. Hash/sec. B+" 1)
set xlabel "Transferências de blocos por junção (escala log)"
set xtics ("500" 500, "1.000" 1000, "2.000" 2000)
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/join-pg-bnl.tsv" using 3:2:4:5 with xerrorbars pt 5 lc rgb "#0072B2" title "BNL", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/join-pg-sort_merge.tsv" using 3:2:4:5 with xerrorbars pt 9 lc rgb "#D55E00" title "Sort-Merge", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/join-pg-hash.tsv" using 3:2:4:5 with xerrorbars pt 7 lc rgb "#009E73" title "Partition-Hash"
unset output
