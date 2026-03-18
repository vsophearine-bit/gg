for (let index = 0; index < 2; index++) {
    basic.showLeds(`
        . # . # .
        . . . . .
        # # . # #
        # # . # #
        . . . . .
        `)
    basic.pause(1000)
    basic.showLeds(`
        # . # . #
        # # # # #
        . . # . .
        . . # . .
        # # # # #
        `)
    basic.showArrow(ArrowNames.North)
    basic.showArrow(ArrowNames.NorthEast)
    basic.showArrow(ArrowNames.East)
    basic.showArrow(ArrowNames.SouthEast)
    basic.showArrow(ArrowNames.South)
    basic.showArrow(ArrowNames.SouthWest)
    basic.showArrow(ArrowNames.West)
    basic.showArrow(ArrowNames.NorthWest)
    basic.showNumber(1)
    basic.clearScreen()
}
basic.forever(function on_forever() {
    basic.showLeds(`
        . . . . .
        . . . . .
        . . # . .
        . . . . .
        . . . . .
        `)
    basic.showLeds(`
        . . # . .
        . . # . .
        # # # # #
        . . # . .
        . . # . .
        `)
    basic.showLeds(`
        . . # . .
        . # # # .
        # # # # #
        . . # . .
        . . # . .
        `)
    basic.showLeds(`
        . # . # .
        # # # . .
        # # # # #
        . # # # .
        . . # . .
        `)
})
basic.clearScreen()
