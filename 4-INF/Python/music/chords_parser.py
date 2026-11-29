
### LIBRARIES ###

import sys as sys
import tabulate as tab



### CONSTANTS ###

ansi_style_table = \
{
  'yellow':         '\033[1;93m',
  'blue':           '\033[1;94m',
  'italic':         '\033[3m',
  'underline':      '\033[4m',
  'end':            '\033[0m',
}

full_scale = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

scale_grades_list = \
{
  '1^':     0,
  '3+^':    4,
  '3-^':    3,
  '5^':     7,
  '2^':     2,
  '4^':     5,
  '6^':     9,
  '9^':     14,
  '7-^':    10,
  '7+^':    11,
}

chord_variations_list = \
{
  '':       ['1^', '3+^', '5^'],              # major
  'm':      ['1^', '3-^', '5^'],              # minor
  'sus2':   ['1^', '2^', '5^'],               # suspended 2nd
  'sus4':   ['1^', '4^', '5^'],               # suspended 4th
  '5':      ['1^', '5^'],                     # 5th without 3rd (power-chord)
  'add6':   ['1^', '3+^', '5^', '6^'],        # major with 6th
  'add9':   ['1^', '3+^', '5^', '9^'],        # major with 9th
  '7':      ['1^', '3+^', '5^', '7-^'],       # major with 7th minor
  'maj7':   ['1^', '3+^', '5^', '7+^'],       # major with 7th major
  'm7':     ['1^', '3-^', '5^', '7-^'],       # minor with 7th minor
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
  if len(input_args) != 1 + args_offset :
    err_msg = 'Invalid number of inputs arguments: 1 expected'
    throw_exception(err_msg)
  return input_args[args_offset]

def preliminary_checks( chord_id ) :
  # check chord base
  chord_base = ''
  for note_id in full_scale :
    if chord_id.startswith(note_id) :
      chord_base = note_id
      break
  if not(chord_base) :
    err_msg = 'Invalid chord base: ' + str(chord_id)
    throw_exception(err_msg)
  # check chord variant
  chord_var = chord_id[len(chord_base):]
  if not(chord_var in chord_variations_list.keys()) :
    err_msg = 'Invalid chord variant: ' + str(chord_var)
    throw_exception(err_msg)
  return chord_base, chord_var

def get_note_from_offset( base_note, ofst_idx ) :
  notes_num = len(full_scale)
  base_idx = full_scale.index(base_note)
  ofst_note = full_scale[(base_idx + ofst_idx) % notes_num]
  return ofst_note

def get_notes_from_chord( chord_base, chord_var ) :
  grades_dict = {}
  for note_grade in chord_variations_list[chord_var] :
    note_id = get_note_from_offset(chord_base, scale_grades_list[note_grade])
    grades_dict[note_grade] = note_id
  return grades_dict

def format_grades( grades_dict ) :
  grades_list = []
  for grade_key in grades_dict.keys() :
    grades_list.append([grade_key, grades_dict[grade_key]])
  grades_string = tab.tabulate(grades_list, headers=[chord_id, 'chord'], tablefmt="grid", numalign="center", stralign="left", maxcolwidths=None)
  return grades_string



### PROCESSING ###

chord_id = fetch_argument(sys.argv)
chord_base, chord_var = preliminary_checks(chord_id)
grades_dict = get_notes_from_chord(chord_base, chord_var)



### RESULTS ###

print('+++++++++++++++++++++')
print('+++ CHORDS PARSER +++')
print('+++++++++++++++++++++\n')
print(format_grades(grades_dict))



### NOTES ###

# 1. How to use the scripts
#    - run "cls && chords_parser.py CHORD" (e.g. CHORD = Cm7)
