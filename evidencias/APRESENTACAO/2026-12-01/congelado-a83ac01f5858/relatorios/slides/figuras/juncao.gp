set encoding utf8
set terminal pdfcairo enhanced color size 5.3in,1.85in font "Latin Modern Sans,13"
set lmargin 11
set rmargin 1
set tmargin 2
set bmargin 3
set key outside top center horizontal font ",11"
set logscale x
set grid xtics lc rgb "#dddddd"
set border 1
set tics nomirror
set xlabel "Transferências (blocos/op.)" font ",12" offset 0,0.5
set output "juncao.pdf"
set xrange [1000:200000]
set yrange [0.5:3.5]
set ytics ("Heap/Heap" 1, "B+/B+" 2, "Hash/Hash" 3)
set xtics ("1000" 1000, "10000" 10000, "100000" 100000)
plot "juncao.tsv" using 2:($1-0.15) with points pt 7 ps 1.15 lc rgb "#21618c" title "BNL", \
     "juncao.tsv" using 3:1 with points pt 5 ps 1.15 lc rgb "#c05a11" title "Sort-Merge", \
     "juncao.tsv" using 4:($1+0.15) with points pt 9 ps 1.15 lc rgb "#247a52" title "Partition-Hash"
