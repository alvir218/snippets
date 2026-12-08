for i in range(0,len(page)):
    for j in range(0,len(page[i].blocks)):
        for k in range(0,len(page[i].blocks[j].lines)):
            for l in range(0,len(page[i].blocks[j].lines[k].words)):
                print(page[i].blocks[j].lines[k].words[l].value)
# #tags
# #ch_a_15h
# #ch_a_2wd

