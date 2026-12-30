package com.jk.explore.problems.leetcode.p0609.v1;

import java.util.ArrayList;
import java.util.List;

public class DuplicateFiles {

    public List<List<String>> findDuplicate(String[] paths) {
        List<String[]> files = new ArrayList<>(); // path and content
        for (String line : paths) {
            String[] parts = line.split(" ");
            for (int i = 1; i < parts.length; i++) {
                int open = parts[i].indexOf('(');
                files.add(new String[]{parts[0] + "/" + parts[i].substring(0, open), parts[i].substring(open)});
            }
        }
        boolean[] done = new boolean[files.size()];
        List<List<String>> groups = new ArrayList<>();
        for (int i = 0; i < done.length; i++) {
            if (done[i]) continue;
            List<String> same = new ArrayList<>(List.of(files.get(i)[0]));
            for (int j = i + 1; j < done.length; j++) {
                if (!files.get(i)[1].equals(files.get(j)[1])) continue;
                same.add(files.get(j)[0]);
                done[j] = true;
            }
            if (same.size() > 1) groups.add(same);
        }
        return groups;
    }
}
