
### PARAMETERS ###

cst_tuning = ['B', 'D', 'D', 'D', 'D', 'D']



### CONSTANTS ###

std_tuning = ['E', 'A', 'D', 'G', 'B', 'E']
full_scale = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
notes_num = len(full_scale)
ansi_style_table = \
{
  'yellow':         '\033[1;93m',
  'blue':           '\033[1;94m',
  'italic':         '\033[3m',
  'underline':      '\033[4m',
  'end':            '\033[0m',
}



### FUNCTIONS ###

def throw_exception( error_message ) :
  ''' Function to raise exceptions and highlight error message. '''
  # define terminal colors for error and reset modes
  err_color = ansi_style_table['yellow']
  rst_color = ansi_style_table['end']
  # concatenate error message and throw exception
  err_msg = err_color + error_message + rst_color
  # trigger error
  raise Exception(err_msg)

def preliminary_checks( ) :
  # check custom notes number
  if len(cst_tuning) != strings_num :
    err_msg = 'Invalid number of strings: ' + str(len(cst_tuning))
    throw_exception(err_msg)
  # check custom notes IDs
  for cst_note in cst_tuning :
    if not(cst_note in full_scale) :
      err_msg = 'Invalid note: ' + str(cst_note)
      throw_exception(err_msg)

def get_note_from_offset( base_note, ofst_idx ) :
  base_idx = full_scale.index(base_note)
  ofst_note = full_scale[(base_idx + ofst_idx) % notes_num]
  return ofst_note

def format_notes( tuning_list ) :
  tuning_string = ''
  for idx in range(len(tuning_list)) :
    tuning_string += tuning_list[idx]
    if idx < len(tuning_list) - 1 :
      tuning_string += ' '
  return tuning_string



### PROCESSING ###

strings_num = len(std_tuning)
preliminary_checks()
opt_delta_tuning = []
# loop over each string
for string_idx in range(strings_num) :
  cst_note = cst_tuning[string_idx]
  # estimate positive delta tuning
  note_idx = 0
  while get_note_from_offset(std_tuning[string_idx], note_idx) != cst_note :
    note_idx += 1
  pos_delta = note_idx
  # estimate negative delta tuning
  note_idx = 0
  while get_note_from_offset(std_tuning[string_idx], note_idx) != cst_note :
    note_idx -= 1
  neg_delta = note_idx
  # save optimal tuning
  if pos_delta < abs(neg_delta) :
    opt_delta_tuning.append('+' + str(pos_delta))
  else :
    opt_delta_tuning.append(str(neg_delta))
# check if any string needs to be stretched up, and if so provide safe alternative (i.e. down-stretching only)
max_pos_delta = max(list(map(int, opt_delta_tuning)))
if max_pos_delta > 0 :
  neg_delta_tuning = []
  for string_idx in range(strings_num) :
    neg_delta_tuning.append(str(int(opt_delta_tuning[string_idx]) - max_pos_delta))
  cst_safe_tuning = []
  for string_idx in range(strings_num) :
    cst_safe_tuning.append(get_note_from_offset(cst_tuning[string_idx], -max_pos_delta))



### RESULTS ###

#print('+++ TUNER +++')
print('* Original Tuning: ' + format_notes(std_tuning))
print('\n>> Cap.0 | ' + format_notes(cst_tuning) + ' | ' + format_notes(opt_delta_tuning))
if max_pos_delta > 0 :
  print('\n>> Cap.' + str(max_pos_delta) + ' | ' + format_notes(cst_safe_tuning) + ' | ' + format_notes(neg_delta_tuning))



### NOTES ###

# - create chord recognizer
# - create GUI