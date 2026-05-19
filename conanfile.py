from conan import ConanFile
from conan.tools.cmake import CMakeToolchain, CMake, cmake_layout, CMakeDeps
from conan.errors import ConanInvalidConfiguration


def _get_board(board: str):
    board_map = {
        "atmega2560": "mega",
        "atmega328p": "standard",
        "atmega32u4": "leonardo",
    }
    return board_map.get(board)


class arduinoRecipe(ConanFile):
    name = "arduino"
    version = "1.0.0"
    package_type = "library"

    # Optional metadata
    license = "<Put the package license here>"
    author = "<Put your name here> <And your email here>"
    url = "<Package recipe repository url here, for issues about the package>"
    description = "<Description of arduino-core package here>"
    topics = ("<Put some tag here>", "<here>", "<and here>")

    # Binary configuration
    settings = "os", "compiler", "build_type", "arch"
    options = {"shared": [True, False], "fPIC": [True, False]}
    default_options = {"shared": False, "fPIC": False}

    # Sources are located in the same place as this recipe, copy them to the recipe
    exports_sources = "CMakeLists.txt", "cores/*", "variants/*"

    _supported_boards = ["atmega2560", "atmega328p", "atmega32u4"]

    def validate(self):
        if self.settings.os != "Arduino":
            raise ConanInvalidConfiguration(
                f"{self.settings.os} is not Arduino! Only Arduino os is supported"
            )

        if self.options.shared:
            raise ConanInvalidConfiguration(
                "Shared libraries are not supported on arduino"
            )

        if self.options.fPIC:
            raise ConanInvalidConfiguration("fPIC not supported")

        if self.settings.os.board not in self._supported_boards:
            raise ConanInvalidConfiguration(
                f"{self.settings.os.board} is not a know board. Available boards are: {_supported_boards}"
            )

    def layout(self):
        cmake_layout(self)

    def generate(self):
        deps = CMakeDeps(self)
        deps.generate()
        tc = CMakeToolchain(self)
        tc.variables["ARDUINO_VARIANT"] = _get_board(str(self.settings.os.board))
        tc.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.components["core"].libs = ["arduino_core"]
        self.cpp_info.components["core"].set_property("cmake_target_name", "arduino::core")
