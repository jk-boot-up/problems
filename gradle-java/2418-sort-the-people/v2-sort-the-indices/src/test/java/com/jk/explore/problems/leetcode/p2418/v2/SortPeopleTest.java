package com.jk.explore.problems.leetcode.p2418.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SortPeopleTest {

    private final SortPeople solution = new SortPeople();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"Mary","Emma","John"}, solution.sortPeople(new String[]{"Mary","John","Emma"}, new int[]{180, 165, 170}));
        assertArrayEquals(new String[]{"Bob","Alice","Bob"}, solution.sortPeople(new String[]{"Alice","Bob","Bob"}, new int[]{155, 185, 150}));
    }
}
