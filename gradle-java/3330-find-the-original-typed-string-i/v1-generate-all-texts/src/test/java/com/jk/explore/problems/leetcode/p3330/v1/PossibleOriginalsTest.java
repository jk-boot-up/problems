package com.jk.explore.problems.leetcode.p3330.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PossibleOriginalsTest {

    private final PossibleOriginals solution = new PossibleOriginals();

    @Test
    void examples() {
        assertEquals(5, solution.possibleStringCount("abbcccc"));
        assertEquals(1, solution.possibleStringCount("abcd"));
        assertEquals(4, solution.possibleStringCount("aaaa"));
    }
}
