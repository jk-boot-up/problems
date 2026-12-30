package com.jk.explore.problems.leetcode.p1443.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class CollectApplesTest {

    private final CollectApples solution = new CollectApples();

    @Test
    void examples() {
        assertEquals(8, solution.minTime(7, new int[][]{{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}}, List.of(false, false, true, false, true, true, false)));
        assertEquals(6, solution.minTime(7, new int[][]{{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}}, List.of(false, false, true, false, false, true, false)));
        assertEquals(0, solution.minTime(7, new int[][]{{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}}, List.of(false, false, false, false, false, false, false)));
        assertEquals(4, solution.minTime(4, new int[][]{{0, 2}, {0, 3}, {1, 2}}, List.of(false, true, false, false)));
    }
}
