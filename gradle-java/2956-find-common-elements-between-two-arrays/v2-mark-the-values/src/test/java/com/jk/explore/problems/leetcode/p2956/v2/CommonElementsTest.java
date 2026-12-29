package com.jk.explore.problems.leetcode.p2956.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CommonElementsTest {

    private final CommonElements solution = new CommonElements();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 1}, solution.findIntersectionValues(new int[]{2, 3, 2}, new int[]{1, 2}));
        assertArrayEquals(new int[]{3, 4}, solution.findIntersectionValues(new int[]{4, 3, 2, 3, 1}, new int[]{2, 2, 5, 2, 3, 6}));
        assertArrayEquals(new int[]{0, 0}, solution.findIntersectionValues(new int[]{3, 4, 2, 3}, new int[]{1, 5}));
    }
}
