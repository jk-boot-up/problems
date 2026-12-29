package com.jk.explore.problems.leetcode.p3208.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AlternatingGroupsTest {

    private final AlternatingGroups solution = new AlternatingGroups();

    @Test
    void examples() {
        assertEquals(3, solution.numberOfAlternatingGroups(new int[]{0, 1, 0, 1, 0}, 3));
        assertEquals(2, solution.numberOfAlternatingGroups(new int[]{0, 1, 0, 0, 1, 0, 1}, 6));
        assertEquals(0, solution.numberOfAlternatingGroups(new int[]{1, 1, 0, 1}, 4));
        assertEquals(4, solution.numberOfAlternatingGroups(new int[]{0, 1, 0, 1}, 3));
    }
}
