package com.jk.explore.problems.leetcode.p0953.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AlienDictionaryTest {

    private final AlienDictionary solution = new AlienDictionary();

    @Test
    void examples() {
        assertTrue(solution.isAlienSorted(new String[]{"hello","leetcode"}, "hlabcdefgijkmnopqrstuvwxyz"));
        assertFalse(solution.isAlienSorted(new String[]{"word","world","row"}, "worldabcefghijkmnpqstuvxyz"));
        assertFalse(solution.isAlienSorted(new String[]{"apple","app"}, "abcdefghijklmnopqrstuvwxyz"));
        assertTrue(solution.isAlienSorted(new String[]{"app","apple"}, "abcdefghijklmnopqrstuvwxyz"));
    }
}
