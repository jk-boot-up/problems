package com.jk.explore.problems.leetcode.p0321.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CreateMaximumNumberTest {

    private final CreateMaximumNumber solution = new CreateMaximumNumber();

    @Test
    void examples() {
        assertArrayEquals(new int[]{9, 8, 6, 5, 3}, solution.maxNumber(new int[]{3, 4, 6, 5}, new int[]{9, 1, 2, 5, 8, 3}, 5));
        assertArrayEquals(new int[]{6, 7, 6, 0, 4}, solution.maxNumber(new int[]{6, 7}, new int[]{6, 0, 4}, 5));
        assertArrayEquals(new int[]{9, 8, 9}, solution.maxNumber(new int[]{3, 9}, new int[]{8, 9}, 3));
        assertArrayEquals(new int[]{0}, solution.maxNumber(new int[]{0}, new int[]{0}, 1));
    }
}
