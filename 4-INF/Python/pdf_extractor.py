'''
' PDF ANNOTATIONS EXTRACTOR 
'''
### LIBRARIES ###

import fitz                                                                         # requires "pip install PyMuPDF"
from os import system                                                               # to call "clear" or "cls" shell functions



### PARAMETERS ###

file_path = "H:/Ebooks/Quotes/"                                                     # path to .pdf file
file_name = "L'ultima pagina (Susanna Schimperna, 2020)"                            # name of .pdf file to be scanned [NB: see NOTE#1]
annot_type = 'Underline'                                                            # annotations type to search (use 'Highlight' or 'Underline')
delta = [5, 5]                                                                      # delta for annotations boundary for X-Y coordinates [NB: to be adjusted for specific file]
sep_char = '\n\n'                                                                   # separation-characters added between consecutive annotations
adjust_flag = True                                                                  # flag for automatic text adjustments (add full stops at the end of quote, capitalize first character of quote, etc)



### CONSTANTS ###

input_ext = '.pdf'                                                                  # input file extension
output_ext = '.txt'                                                                 # output file extension

word_struct_idx = \
{
  'upper_left_x':     0,                                                            # upper-left point X-coordinate index within original word structure
  'upper_left_y':     1,                                                            # upper-left point Y-coordinate index within original word structure
  'bottom_right_x':   2,                                                            # bottom-right point X-coordinate index within original word structure
  'bottom_right_y':   3,                                                            # bottom-right point Y-coordinate index within original word structure
  'chars':            4,                                                            # word text/characters index within original word structure
}                                                                    

annot_struct_idx = \
{
  'upper_left':     0,                                                              # upper-left point coordinates index within .pdf annotation structure
  'bottom_right':   -1,                                                             # bottom-right point coordinates index within .pdf annotation structure
}

coord_idx = \
{
  'x':  0,
  'y':  1,
}



### FUNCTIONS ###

def append_sorted_annot( ann_coords, new_coord, cnt ) :
    """ Function to append new annotation to list in appearance order. """
    if cnt == 0 :
      ann_coords.append(new_coord)
    else :
      for j in range(cnt) :
        if (new_coord[annot_struct_idx['upper_left']][coord_idx['y']] < ann_coords[j][annot_struct_idx['upper_left']][coord_idx['y']]) or \
          (new_coord[annot_struct_idx['upper_left']][coord_idx['y']] == ann_coords[j][annot_struct_idx['upper_left']][coord_idx['y']] and \
          new_coord[annot_struct_idx['upper_left']][coord_idx['x']] < ann_coords[j][annot_struct_idx['upper_left']][coord_idx['x']]) :
          ann_coords.insert(j,new_coord)
          break
        elif j == cnt - 1 :
          ann_coords.append(new_coord)
    return ann_coords

def get_annot_coords( page ) :
    """ Function to retrieve and list all annotations within current page. """
    # initialize the number of annotation within current page
    ann_cnt_pg = 0                                                                  
    ann_coords = []
    annot = page.first_annot
    # scan all annotations within the current page
    while annot :
      if annot.type[1] == annot_type:
        # retrieve annotation coordinates
        coord = [annot.vertices[annot_struct_idx['upper_left']],annot.vertices[annot_struct_idx['bottom_right']]]
        # append new annotation in appearance order (NB: by default it's chronological instead)
        ann_coords = append_sorted_annot(ann_coords[:],coord,ann_cnt_pg)
        ann_cnt_pg += 1
      annot = annot.next
    return ann_coords

def capitalize_text_incipit( ann_text ) :
    """ Function to capitalizethe first alpha character of annotation (in case it's not). """
    for j in range(len(ann_text)) :
        if ann_text[j].isalpha() :
            ann_text = ann_text[:j]+ ann_text[j].capitalize()+ann_text[j+1:]
            break
        print(ann_text[j])
    return ann_text

def change_wrong_end_char( ann_text ) :
    """ Function to correct final punctuation of annotation or insert if not present. """
    wrong_end_char = [";", ":", ","]
    if ann_text[-1] in wrong_end_char :
        ann_text = ann_text[:-1] + '.'
    elif ann_text[-1].isalpha() :
        ann_text = ann_text + '.'
    return ann_text

def add_unmatched_char( ann_text ) :
  """ Function to insert unmached characters within annotation. """
  match_char = [('(',')'), ('[',']'), ('“','”'), ('«','»'), ('"','"')]
  for i in range(len(match_char)) :
    if ann_text.count(match_char[i][0]) > ann_text.count(match_char[i][1]) :
      ann_text += match_char[i][1]
      break
  return ann_text
    
def check_adjustments( ann_text ) :
  """ Function to apply adjustment of current annotation. """
  ann_text = capitalize_text_incipit(ann_text)
  ann_text = change_wrong_end_char(ann_text)
  ann_text = add_unmatched_char(ann_text)
  return ann_text

def get_annot_header( annot_cnt_ovrl, annot_cnt_page, page_idx) :
  """ Function to generate the header of a new annotation. """
  header = '[#' + str(annot_cnt_ovrl + annot_cnt_page + 1) + ' | p.' + str(page_idx + 1) + ']'
  return header

def get_word_coords( pg_words, word_idx ) :
  """ Function to retrieve starting/final coordinates of input word. """
  word_coords = [[pg_words[word_idx][word_struct_idx['upper_left_x']], pg_words[word_idx][word_struct_idx['upper_left_y']]], \
                 [pg_words[word_idx][word_struct_idx['bottom_right_x']], pg_words[word_idx][word_struct_idx['bottom_right_y']]]]
  return word_coords

def check_start_condition( word_coords, annot_coords ) :
  """ Function to check the condition for start copying a new annotation. """
  start_flag = False
  # verify if word position gets inside the annotation box
  if (word_coords[annot_struct_idx['upper_left']][coord_idx['x']] - annot_coords[annot_struct_idx['upper_left']][coord_idx['x']] >= -delta[coord_idx['x']]) and \
      (abs(word_coords[annot_struct_idx['upper_left']][coord_idx['y']] - annot_coords[annot_struct_idx['upper_left']][coord_idx['y']]) < delta[coord_idx['y']]) :
      start_flag = True
  return start_flag

def check_end_condition( word_coords, annot_coords) :
  """ Function to check the condition for start copying a new annotation. """
  end_flag = False
  # verify if word position is no more inside the annotation box
  if (word_coords[annot_struct_idx['bottom_right']][coord_idx['x']]-annot_coords[annot_struct_idx['bottom_right']][coord_idx['x']] > delta[coord_idx['x']] and \
    abs(word_coords[annot_struct_idx['bottom_right']][coord_idx['y']]-annot_coords[annot_struct_idx['bottom_right']][coord_idx['y']]) < delta[coord_idx['y']]) or \
    word_coords[annot_struct_idx['bottom_right']][coord_idx['y']]-annot_coords[annot_struct_idx['bottom_right']][coord_idx['y']] > delta[coord_idx['y']] :
    end_flag = True
  return end_flag



### PROCESSING ###

# load data structure of pdf file
file_struct = fitz.open(file_path+file_name + input_ext)
# retrieve overall number of pages
pages_num = len(file_struct)
# initialize overall annotations counter and text
annot_text_ovrl = ''
annot_cnt_ovrl = 0
# initialize flag indicating annotation-overflow between consecutive pages
annot_ovflow_flag = False                                                                  
# loop over file pages
for page_idx, page_struct in enumerate(file_struct) :
  # retrieve annotations coordinatinates within current page
  annots_list = get_annot_coords(page_struct)
  # check list is not empty
  if annots_list :
    # retrieve all words within current page
    page_words = page_struct.get_text_words()
    words_num = len(page_words)
    # loop over page annotations
    for annot_idx, annot_coords in enumerate(annots_list) :
      # retrieve annotation header and append it to overall output text
      annot_header = get_annot_header(annot_cnt_ovrl, annot_idx, page_idx)
      annot_text_ovrl += annot_header
      # reset page annotation text if overflow flag if deasserted
      if annot_ovflow_flag == False :
          page_annot_text = ''
      # reset state machine
      state = 'SEARCH'
      # loop over page words
      for word_idx in range(words_num) :
        # retrieve word coordinates
        word_coords = get_word_coords(page_words, word_idx)
        # SEARCH: annotation match has not started yet
        if state == 'SEARCH' :
          # check if the beginning of a new annotation has been found
          if check_start_condition(word_coords,annot_coords) == True :
            # check if an overflow is ongoing (so to add 1st word of the page to previous annotation)
            if (word_idx <= 1) and (annot_ovflow_flag == True) :
                annot_text_ovrl = annot_text_ovrl[: -len(annot_header)]
                annot_cnt_ovrl -= 1
                annot_ovflow_flag = False
            # add new word to annotation text
            page_annot_text += ' ' + page_words[word_idx][word_struct_idx['chars']]
            # update to next state
            state = 'COPY'
        # COPY: annotation is ongoing and being copied to page temporary text
        elif state == 'COPY' :
          # check if the end of current annotation has been found
          if check_end_condition(word_coords,annot_coords) == True :
            if adjust_flag == True :
              # NB: this condition is checked only at end of annotation (but not in case of overflow, since there the for-loop is broken before)
              page_annot_text = check_adjustments(page_annot_text)        
            break
          else :
            # add current word to page annotation text
            page_annot_text += ' ' + page_words[word_idx][word_struct_idx['chars']]
        # assert overflow flag in case page is over and current annotation still ongoing
        if (state == 'COPY') and (word_idx == words_num - 1) :
          annot_ovflow_flag = True
        # case handling new page not starting with an annotation even if overflow flag is asserted
        elif (word_idx > 1) and (annot_ovflow_flag == True) :
          # stop previous annotation and append it to overall output text
          annot_text_ovrl = annot_text_ovrl[:-len(annot_header)]
          annot_text_ovrl += page_annot_text+sep_char                           
          annot_text_ovrl += annot_header
          page_annot_text = ''
          annot_ovflow_flag = False
      # copy page temporary text to overall output text if pages ended with overflow inactive
      if (annot_ovflow_flag == False) or (page_idx == pages_num - 1) :
        annot_text_ovrl += page_annot_text+sep_char
    # increase annotation counter
    annot_cnt_ovrl += len(annots_list)
  # case handling new page with no annotations but previous page with overflow active
  elif annot_ovflow_flag :
    # stop previous annotation and append it to overall output text
    annot_text_ovrl += page_annot_text+sep_char                                   
    annot_ovflow_flag = False
# remove final unneeded separation-characters
annot_text_ovrl = annot_text_ovrl[: -len(sep_char)]
with open(file_path + file_name + output_ext, 'w', encoding='utf-8') as fid :
  # dump all annotations to output .txt file
  fid.write(annot_text_ovrl)



### RESULTS ###

system("cls")
print("\n" + annot_text_ovrl)
print("\n -----------\n")
print(" - Scanned file : " + file_name + '.pdf')
print(" - Number of pages : " + str(pages_num))
print(" - Number of " + annot_type.lower() + "s : " + str(annot_cnt_ovrl))



### NOTES ###

# 1. Keep in mind these highlight/underline rules on .pdf files:
#    - always annotate until the next space (since spaces act as delimites within text);
#    - for owerflowing annotation between consecutive pages, apply two separete annotations (re-merging will be then handledby this script);
#    - in case of long annotations within a single page, always apply a single annotation (i.e. do not break into multiple ones).

# 2. For more info see "https://medium.com/@vinitvaibhav9/extracting-pdf-ann_coords-using-python-9512af43a6d".
