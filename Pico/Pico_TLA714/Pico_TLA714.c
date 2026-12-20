#include <stdio.h>
#include "pico/stdlib.h"
#include "hardware/gpio.h"

#define FIRST_GPIO 0
#define LAST_GPIO 29
#define DELAY_MS 100

int main() {
    // Initialize the Pico
    stdio_init_all();
    
    // Initialize all GPIO pins as outputs and set them low
    for (int gpio = FIRST_GPIO; gpio <= LAST_GPIO; gpio++) {
        gpio_init(gpio);
        gpio_set_dir(gpio, GPIO_OUT);
        gpio_put(gpio, 0);
    }
    
    int current_gpio = FIRST_GPIO;
    
    while (true) {
        // Turn off all GPIOs first
        for (int gpio = FIRST_GPIO; gpio <= LAST_GPIO; gpio++) {
            gpio_put(gpio, 0);
        }
        
        // Turn on current GPIO (the "blip")
        gpio_put(current_gpio, 1);
        
        // Wait for the specified delay
        sleep_ms(DELAY_MS);
        
        // Move to next GPIO
        current_gpio++;
        if (current_gpio > LAST_GPIO) {
            current_gpio = FIRST_GPIO;  // Wrap around to start
        }
    }
    
    return 0;
}