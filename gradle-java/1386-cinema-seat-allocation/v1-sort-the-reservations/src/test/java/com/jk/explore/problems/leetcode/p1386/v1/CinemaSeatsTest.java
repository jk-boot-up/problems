package com.jk.explore.problems.leetcode.p1386.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CinemaSeatsTest {

    private final CinemaSeats solution = new CinemaSeats();

    @Test
    void examples() {
        assertEquals(4, solution.maxNumberOfFamilies(3, new int[][]{{1, 2}, {1, 3}, {1, 8}, {2, 6}, {3, 1}, {3, 10}}));
        assertEquals(2, solution.maxNumberOfFamilies(2, new int[][]{{2, 1}, {1, 8}, {2, 6}}));
        assertEquals(4, solution.maxNumberOfFamilies(4, new int[][]{{4, 3}, {1, 4}, {4, 6}, {1, 7}}));
        assertEquals(1999999999, solution.maxNumberOfFamilies(1000000000, new int[][]{{5, 5}}));
    }
}
