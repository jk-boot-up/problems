package com.jk.explore.problems.leetcode.p3071.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WriteLetterYTest {

    private final WriteLetterY solution = new WriteLetterY();

    @Test
    void examples() {
        assertEquals(3, solution.minimumOperationsToWriteY(new int[][]{{1, 2, 2}, {1, 1, 0}, {0, 1, 0}}));
        assertEquals(12, solution.minimumOperationsToWriteY(new int[][]{{0, 1, 0, 1, 0}, {2, 1, 0, 1, 2}, {2, 2, 2, 0, 1}, {2, 2, 2, 2, 2}, {2, 1, 2, 2, 2}}));
        assertEquals(4, solution.minimumOperationsToWriteY(new int[][]{{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}));
    }
}
