package com.jk.explore.problems.leetcode.p1861.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RotatingTheBoxTest {

    private final RotatingTheBox solution = new RotatingTheBox();

    private void check(String expected, String... rows) {
        char[][] in = new char[rows.length][];
        for (int i = 0; i < rows.length; i++) in[i] = rows[i].toCharArray();
        StringBuilder got = new StringBuilder();
        for (char[] r : solution.rotateTheBox(in)) got.append(r).append('/');
        assertEquals(expected + "/", got.toString());
    }

    @Test
    void examples() {
        check("./#/#", "#.#");
        check("#./##/**/..", "#.*.", "##*.");
        check(".##/.##/##*/#*./#.*/#..", "##*.*.", "###*..", "###.#.");
    }
}
