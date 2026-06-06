w="swiss"
freq={}
for cn in w:
    freq[cn]+=1
else:
    freq[cn]=


s="swiss"
freq={}
for ch in s:
    if freq in ch:
        freq[ch]=freq.get(ch,0)+1
    else:
        freq[ch] =1
print (freq)

