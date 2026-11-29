
### LIBRARIES ###

import sys as sys
import tabulate as tab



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

def fetch_argument( input_args ) :
  args_offset = 1
  if len(input_args) != 6 + args_offset :
    err_msg = 'Invalid number of inputs arguments: 6 expected'
    throw_exception(err_msg)
  return input_args[args_offset :]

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

def format_tuning( ) :
  tuning_list = []
  tuning_list.append(['0', ' '.join(cst_tuning), ' '.join(opt_delta_tuning)])
  if max_pos_delta > 0 :
    tuning_list.append([str(max_pos_delta), ' '.join(cst_safe_tuning), ' '.join(neg_delta_tuning)])
  tuning_string = tab.tabulate(tuning_list, headers=['Capo', 'Tuning', 'Delta'], tablefmt="grid", numalign="center", stralign="left", maxcolwidths=None)
  return tuning_string



### PROCESSING ###

strings_num = len(std_tuning)
cst_tuning = fetch_argument(sys.argv)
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

print('++++++++++++++++++++')
print('+++ GUITAR TUNER +++')
print('++++++++++++++++++++\n')
print(format_tuning())



### NOTES ###

# 1. How to use the scripts
#    - run "cls && guitar_tuner.py TUNING" (e.g. TUNING = B D D D D D)



### @TODOS ###

# - create chord recognizer
# - unify with chords parser
# - create GUI and app
