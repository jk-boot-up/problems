package com.jk.explore.problems.leetcode.p1206.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.Random;

import static org.junit.jupiter.api.Assertions.*;

class SkiplistTest {

    @Test
    void examples() {
        Skiplist s = new Skiplist();
        s.add(1);
        s.add(2);
        s.add(3);
        assertFalse(s.search(0));
        s.add(4);
        assertTrue(s.search(1));
        assertFalse(s.erase(0));
        assertTrue(s.erase(1));
        assertFalse(s.search(1));
        s.add(3);
        assertTrue(s.erase(3));
        assertTrue(s.search(3));
        assertTrue(s.erase(3));
        assertFalse(s.search(3));
        Random r = new Random(5);
        int[] count = new int[50];
        for (int i = 0; i < 2000; i++) {
            int x = r.nextInt(50);
            if (r.nextBoolean()) {
                s.add(x);
                count[x]++;
            } else if (s.erase(x)) count[x]--;
        }
        for (int x = 5; x < 50; x++) {
            assertEquals(count[x] > 0, s.search(x));
        }
    }
}
