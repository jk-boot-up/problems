package com.jk.explore.problems.leetcode.p1463.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CherryPickupTwoTest {

    private final CherryPickupTwo solution = new CherryPickupTwo();

    @Test
    void examples() {
        assertEquals(24, solution.cherryPickup(new int[][]{{3, 1, 1}, {2, 5, 1}, {1, 5, 5}, {2, 1, 1}}));
        assertEquals(28, solution.cherryPickup(new int[][]{{1, 0, 0, 0, 0, 0, 1}, {2, 0, 0, 0, 0, 3, 0}, {2, 0, 9, 0, 0, 0, 0}, {0, 3, 0, 5, 4, 0, 0}, {1, 0, 2, 3, 0, 0, 6}}));
        assertEquals(2, solution.cherryPickup(new int[][]{{1, 1}, {0, 0}}));
    }
}
