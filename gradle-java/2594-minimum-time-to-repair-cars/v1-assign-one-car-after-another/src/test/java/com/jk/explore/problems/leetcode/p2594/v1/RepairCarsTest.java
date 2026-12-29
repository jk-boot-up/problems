package com.jk.explore.problems.leetcode.p2594.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RepairCarsTest {

    private final RepairCars solution = new RepairCars();

    @Test
    void examples() {
        assertEquals(16L, solution.repairCars(new int[]{4, 2, 3, 1}, 10));
        assertEquals(16L, solution.repairCars(new int[]{5, 1, 8}, 6));
        assertEquals(100000000000000L, solution.repairCars(new int[]{100}, 1000000));
    }
}
