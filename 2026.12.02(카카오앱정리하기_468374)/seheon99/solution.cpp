#include <vector>
#include <algorithm>
#include <iostream>

const int N_APPS_MAX = 100;

const int dx[] = { 0, 1, 0, -1, 0 };
const int dy[] = { 0, 0, 1, 0, -1 };

struct App {
    int x;
    int y;
    int size;
};

int width;
int height;
int n_apps = 0;
App apps[N_APPS_MAX + 1] = {};

void move(int id, int arrow, int distance) {    
    auto [ x, y, size ] = apps[id];
    x += dx[arrow] * distance;
    if (x < 0) {
        x = width - size;
    } else if (x > width - size) {
        x = 0;
    }
    y += dy[arrow] * distance;
    if (y < 0) {
        y = height - size;
    } else if (y > height - size) {
        y = 0;
    }
    apps[id] = { x, y, size };
    
    std::vector<int> affected_ids = {};
    affected_ids.reserve(n_apps);
    for (int i = 1; i <= n_apps; i++) {
        if (i == id) {
            continue ;
        }
        auto [ xi, yi, size_i ] = apps[i];
        const bool x_hit = x < xi + size_i && xi < x + size;
        const bool y_hit = y < yi + size_i && yi < y + size;
        if (x_hit && y_hit) {
            affected_ids.push_back(i);
        }
    }
    std::sort(affected_ids.begin(),
              affected_ids.end(),
              [&arrow](const int& a, const int& b) {
                  if (arrow == 1 || arrow == 3) {
                      return apps[a].x * dx[arrow] > apps[b].x * dx[arrow];
                  } else {
                      return apps[a].y * dy[arrow] > apps[b].y * dy[arrow];
                  }
              });
    for (int id : affected_ids) {
        auto [ xi, yi, size_i ] = apps[id];
        if (arrow == 1) {
            move(id, arrow, x + size - xi);
        } else if (arrow == 2) {
            move(id, arrow, y + size - yi);
        } else if (arrow == 3) {
            move(id, arrow, xi + size_i - x);
        } else if (arrow == 4) {
            move(id, arrow, yi + size_i - y);
        }
    }
}

std::vector<std::vector<int>> solution(
    std::vector<std::vector<int>> board,
    std::vector<std::vector<int>> commands
) {
    height = board.size();
    width = board[0].size();

    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            int id = board[y][x];
            if (id == 0 || apps[id].size > 0) {
                continue ;
            }
            
            int size;
            for (size = 1; x + size < width; size++) {
                if (board[y][x] != board[y][x + size]) {
                    break ;
                }
            }
            apps[id] = { x, y , size };
            n_apps = std::max(n_apps, id);
        }
    }
    
    for (auto& command : commands) {
        move(command[0], command[1], 1);
    }

    std::vector<std::vector<int>> answer(height);
    for (int y = 0; y < height; y++) {
        answer[y].resize(width, 0);
    }
    for (int id = 1; id <= n_apps; id++) {
        const auto [ x, y, size ] = apps[id];
        for (int yi = y; yi < y + size; yi++) {
            for (int xi = x; xi < x + size; xi++) {
                answer[yi][xi] = id;
            }
        }
    }
    return answer;
}

/*
1 1 1 1 2 2
1 1 1 1 2 2
1 1 1 1 3 4
1 1 1 1 5 6
7 7 7 8 8 8
7 7 7 8 8 8
7 7 7 8 8 8
[[1, 1, 1, 1, 2, 2], [1, 1, 1, 1, 2, 2], [1, 1, 1, 1, 3, 4], [1, 1, 1, 1, 5, 6], [8, 8, 8, 7, 7, 7], [8, 8, 8, 7, 7, 7], [8, 8, 8, 7, 7, 7]]
[[2, 2, 1, 1, 1, 1], [2, 2, 1, 1, 1, 1], [3, 4, 1, 1, 1, 1], [5, 6, 1, 1, 1, 1], [7, 7, 7, 8, 8, 8], [7, 7, 7, 8, 8, 8], [7, 7, 7, 8, 8, 8]]
*/

/*
[
    [ 5, 5, 5, 5, 6, 6],
    [ 5, 5, 5, 5, 6, 6],
    [ 5, 5, 5, 5,12,13],
    [ 5, 5, 5, 5, 3, 3],
    [10,11, 2, 2, 3, 3],
    [ 1, 1, 2, 2,14,15],
    [ 1, 1, 4, 4, 4, 4],
    [ 8, 9 ,4, 4, 4, 4],
    [ 7, 7, 4, 4, 4, 4],
    [ 7, 7, 4, 4, 4 ,4]
]
 
[
    [ 5, 5, 5, 5, 6, 6], 
    [ 5, 5, 5, 5, 6, 6], 
    [ 5, 5, 5, 5,12,13], 
    [ 5, 5, 5, 5, 3, 3], 
    [10,11, 2, 2, 3, 3], 
    [14,15, 2, 2, 1, 1], 
    [ 4, 4, 4, 4, 1, 1], 
    [ 4, 4, 4, 4, 8, 9], 
    [ 4, 4, 4, 4, 7, 7], 
    [ 4, 4, 4, 4, 7, 7]
]
*/
// [[5,5,5,5,6,6],[5,5,5,5,6,6],[5,5,5,5,12,13],[5,5,5,5,3,3],[10,11,2,2,3,3],[1,1,2,2,14,15],[1,1,4,4,4,4],[8,9,4,4,4,4],[7,7,4,4,4,4],[7,7,4,4,4,4]]
// [[5,5,5,5,6,6],[5,5,5,5,6,6],[5,5,5,5,12,13],[5,5,5,5,3,3],[10,11,2,2,3,3],[14,15,2,2,1,1],[4,4,4,4,1,1],[4,4,4,4,8,9],[4,4,4,4,7,7],[4,4,4,4,7,7]]
