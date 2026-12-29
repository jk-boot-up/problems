package com.jk.explore.problems.leetcode.p2451.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OddStringTest {

    private final OddString solution = new OddString();

    @Test
    void examples() {
        assertEquals("abc", solution.oddString(new String[]{"adc","wzy","abc"}));
        assertEquals("bob", solution.oddString(new String[]{"aaa","bob","ccc","ddd"}));
        assertEquals("ba", solution.oddString(new String[]{"ba","ab","cd"}));
    }
}
