set encoding utf8
set datafile separator "\t"
set terminal pdfcairo enhanced color size 5.7in,2.5in font "Latin Modern Sans,16"
set border 1 lc rgb "#425868"
set tics nomirror textcolor rgb "#253B4A"
set xtics font ",14"
set ytics font ",15"
set lmargin 13
set rmargin 4
set tmargin 2
set bmargin 3.5
set key outside top center horizontal font ",14"
set grid xtics lc rgb "#DFE5EA"
set output "pequena.pdf"
set xrange [0:68]
set yrange [0.5:3.5]
set ytics ("BNL" 1, "Sort-Merge" 2, "Partition-Hash" 3)
set xlabel "Transferências (blocos/operação)"
plot "pequena.tsv" using (0):1:3:(0) with vectors nohead lw 17 lc rgb "#244D68" title "Leituras", \
     "pequena.tsv" using ($4>0?$3:1/0):1:4:(0) with vectors nohead lw 17 lc rgb "#728A9B" title "Escritas", \
     "pequena.tsv" using 5:1:(sprintf("%.0f",$5)) with labels offset char 1,0 left tc rgb "#17384E" notitle
