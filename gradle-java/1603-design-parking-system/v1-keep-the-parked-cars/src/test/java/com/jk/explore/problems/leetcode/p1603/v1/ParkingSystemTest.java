package com.jk.explore.problems.leetcode.p1603.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ParkingSystemTest {

    @Test
    void examples() {
        ParkingSystem p = new ParkingSystem(1, 1, 0);
        assertTrue(p.addCar(1));
        assertTrue(p.addCar(2));
        assertFalse(p.addCar(3));
        assertFalse(p.addCar(1));
    }
}
