package com.jk.explore.problems.leetcode.p1436.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class DestinationCityTest {

    private final DestinationCity solution = new DestinationCity();

    @Test
    void examples() {
        assertEquals("Sao Paulo", solution.destCity(List.of(List.of("London", "New York"), List.of("New York", "Lima"), List.of("Lima", "Sao Paulo"))));
        assertEquals("A", solution.destCity(List.of(List.of("B", "C"), List.of("D", "B"), List.of("C", "A"))));
        assertEquals("Z", solution.destCity(List.of(List.of("A", "Z"))));
    }
}
