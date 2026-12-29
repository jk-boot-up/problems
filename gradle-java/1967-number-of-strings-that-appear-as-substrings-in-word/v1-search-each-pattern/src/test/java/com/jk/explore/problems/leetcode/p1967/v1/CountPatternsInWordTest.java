package com.jk.explore.problems.leetcode.p1967.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountPatternsInWordTest {

    private final CountPatternsInWord solution = new CountPatternsInWord();

    @Test
    void examples() {
        assertEquals(3, solution.numOfStrings(new String[]{"a","abc","bc","d"}, "abc"));
        assertEquals(2, solution.numOfStrings(new String[]{"a","b","c"}, "aaaaabbbbb"));
        assertEquals(3, solution.numOfStrings(new String[]{"a","a","a"}, "ab"));
        assertEquals(3, solution.numOfStrings(new String[]{"he","she","hers","his"}, "ushers"));
    }
}
