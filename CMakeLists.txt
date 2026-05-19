
cmake_minimum_required(VERSION 4.2)
project(home C CXX ASM)

message(STATUS "Arduino variant: ${ARDUINO_VARIANT}")

add_library(arduino_core STATIC)

target_sources(arduino_core PRIVATE
        cores/arduino/abi.cpp
        cores/arduino/CDC.cpp
        cores/arduino/HardwareSerial.cpp
        cores/arduino/HardwareSerial0.cpp
        cores/arduino/HardwareSerial1.cpp
        cores/arduino/HardwareSerial2.cpp
        cores/arduino/HardwareSerial3.cpp
        cores/arduino/hooks.c
        cores/arduino/IPAddress.cpp
        cores/arduino/main.cpp
        cores/arduino/new.cpp
        cores/arduino/PluggableUSB.cpp
        cores/arduino/Print.cpp
        cores/arduino/Stream.cpp
        cores/arduino/Tone.cpp
        cores/arduino/USBCore.cpp
        cores/arduino/WInterrupts.c
        cores/arduino/wiring.c
        cores/arduino/wiring_analog.c
        cores/arduino/wiring_digital.c
        cores/arduino/wiring_pulse.c
        cores/arduino/wiring_pulse.S
        cores/arduino/wiring_shift.c
        cores/arduino/WMath.cpp
        cores/arduino/WString.cpp

        PUBLIC FILE_SET HEADERS
        BASE_DIRS cores/arduino variants/${ARDUINO_VARIANT}
        FILES
        cores/arduino/Arduino.h
        cores/arduino/binary.h
        cores/arduino/Client.h
        cores/arduino/HardwareSerial.h
        cores/arduino/HardwareSerial_private.h
        cores/arduino/IPAddress.h
        cores/arduino/new
        cores/arduino/PluggableUSB.h
        cores/arduino/Print.h
        cores/arduino/Printable.h
        cores/arduino/Server.h
        cores/arduino/Stream.h
        cores/arduino/Udp.h
        cores/arduino/USBAPI.h
        cores/arduino/USBCore.h
        cores/arduino/USBDesc.h
        cores/arduino/WCharacter.h
        cores/arduino/wiring_private.h
        cores/arduino/WString.h

        # variants
        variants/${ARDUINO_VARIANT}/pins_arduino.h
)

add_library(arduino::core ALIAS arduino_core)
install(TARGETS arduino_core FILE_SET HEADERS)
