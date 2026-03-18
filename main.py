for index in range(2):
    basic.show_leds("""
        . # . # .
        . . . . .
        # # . # #
        # # . # #
        . . . . .
        """)
    basic.pause(1000)
    basic.show_leds("""
        # . # . #
        # # # # #
        . . # . .
        . . # . .
        # # # # #
        """)
    basic.show_arrow(ArrowNames.NORTH)
    basic.show_arrow(ArrowNames.NORTH_EAST)
    basic.show_arrow(ArrowNames.EAST)
    basic.show_arrow(ArrowNames.SOUTH_EAST)
    basic.show_arrow(ArrowNames.SOUTH)
    basic.show_arrow(ArrowNames.SOUTH_WEST)
    basic.show_arrow(ArrowNames.WEST)
    basic.show_arrow(ArrowNames.NORTH_WEST)
    basic.show_number(1)
    basic.clear_screen()

def on_forever():
    basic.show_leds("""
        . . . . .
        . . . . .
        . . # . .
        . . . . .
        . . . . .
        """)
    basic.show_leds("""
        . . # . .
        . . # . .
        # # # # #
        . . # . .
        . . # . .
        """)
    basic.show_leds("""
        . . # . .
        . # # # .
        # # # # #
        . . # . .
        . . # . .
        """)
    basic.show_leds("""
        . # . # .
        # # # . .
        # # # # #
        . # # # .
        . . # . .
        """)
basic.forever(on_forever)

basic.clear_screen()