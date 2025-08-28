from graphs import *
from test_functions import *
from get_iso import *

#print(f'A edges:{A.edges()},\nB edges:{B.edges()}')
#iso = get_iso(A,B)

iso_F_N4 = get_iso(F,N4)
# test_text_wise(F,N4,iso_F_N4)
# print(iso_F_N4)
test_visual(F,N4,iso_F_N4)
# draw_graphs([F,N2,N3,N4,N5])