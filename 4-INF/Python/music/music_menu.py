
### LIBRARIES ###

import curses                                         # requires "pip install windows-curses"



### PARAMETERS ###

color_dict = \
{
  'entry_idle' :
  {
    'fg':   curses.COLOR_CYAN,
    'bg':   curses.COLOR_BLACK,
  },
  'entry_selected' :
  {
    'fg':   curses.COLOR_BLACK,
    'bg':   curses.COLOR_CYAN,
  },
}

MENU_OPTIONS = [
    'Option 1',
    'Option 2',
    'Option 3',
    'Exit',
]



### FUNCTIONS ###

def initialize_colors( ) :
  curses.start_color()
  color_pairs = {}
  for color_idx, color_key in enumerate(color_dict.keys()) :
    curses.init_pair(color_idx + 1, color_dict[color_key]['fg'], color_dict[color_key]['bg'])
    color_pairs[color_key] = curses.color_pair(color_idx + 1)
  return color_pairs

def display_menu(window) :
  selected_line_idx = 0
  while True :
    # clear screen
    window.clear()
    # add top-title
    window.addstr('PICK AN OPTION:\n\n', color_pairs['entry_idle'] | curses.A_UNDERLINE)
    for i in range(len(MENU_OPTIONS)):
        # add idle-coloored option index
        window.addstr(str(i + 1) +'. ', color_pairs['entry_idle'])
        # add menu option
        window.addstr(MENU_OPTIONS[i] + '\n', color_pairs['entry_selected'] if i == selected_line_idx else color_pairs['entry_idle'])
    try :
      input_char = -1
      while input_char == -1 :
        # check if input character has been provided by user
        input_char = window.getch()
      # parse UP key action
      if input_char == curses.KEY_UP :
        # change selected line to previous
        selected_line_idx = (selected_line_idx - 1 + len(MENU_OPTIONS)) % len(MENU_OPTIONS)
      # parse DOWN key action
      elif input_char == curses.KEY_DOWN:
        # change selected line to next
        selected_line_idx = (selected_line_idx + 1) % len(MENU_OPTIONS)
      # parse ENTER key action (NB: ENTER key = "\n" if curses.nonl() is called)
      elif (input_char == curses.KEY_ENTER) or (chr(input_char) in '\n') :
        # Check if EXIT action is requested (assuming this is always at the bottom of the list)
        if selected_line_idx == len(MENU_OPTIONS) - 1 :
          #De-initialize the library, and return terminal to normal status
          curses.endwin()
          break
        else :
          window.addstr('\nYou choose ' + MENU_OPTIONS[selected_line_idx] + ' (press any key to proceed)\n')
          window.nodelay(False)
          window.getch()
          window.nodelay(True)
      else:
        window.addstr('\nThe pressed key "{}" ({}) is not associated to any menu function\n'.format(chr(input_char), input_char))
        window.nodelay(False)
        window.getch()
        window.nodelay(True)
    except KeyboardInterrupt :
      # stop execution upon Ctrl+C shortcut
      curses.endwin()
      break



### PROCESSING ###

if __name__ == '__main__':
  window = curses.initscr()                             # initialize the library and return a WindowObject representing the whole screen
  window.keypad(True)                                   # allow escape sequences generated via keyboard to be interpreted by curses
  curses.cbreak()                                       # keys are read one by one (no need to wait for Enter or new line)
  curses.noecho()                                       # echoing of input characters is turned off
  window.nodelay(True)                                  # makes input reads non-blocking, i.e. script does not pause waiting for a key press (when no input is ready -1 is returned)
  color_pairs = initialize_colors()
  display_menu(window)



### NOTES ###

# 1. References for Python's curses:
#   - https://docs.python.org/2/library/curses.html
#   - https://docs.python.org/3/howto/curses.html
