# Third-Party Licenses

Original scripts, configuration files, and dotfiles created for this repository are licensed under the GNU Affero General Public License v3.0 or later.

Some files in this repository come from or are derived from third-party projects. These files keep their original licenses and copyright notices.

If a file contains its own license header, SPDX identifier, metadata license field, or bundled license file, that notice takes precedence for that file.

## Optional Niri desktop tuning

- `resources/niri-tuning/niri-26.04.patch` modifies [Niri v26.04](https://github.com/YaLTeR/niri/tree/v26.04) under [GPL-3.0-or-later](https://github.com/YaLTeR/niri/blob/v26.04/LICENSE). Includes the [renderer cache cleanup by Ivan Molodetskikh](https://github.com/YaLTeR/niri/commit/a5920c9c3db8720074955276b87df7b1958ef9e2), input changes and local build adjustments.
- `resources/niri-tuning/smithay.patch` modifies [Smithay ff5fa7d](https://github.com/Smithay/smithay/tree/ff5fa7df392cecfba049ffed55cdaa4e98a8e7ef) and adapts [PR 2151](https://github.com/Smithay/smithay/pull/2151), enabling retention of the previous buffer by default.

MIT License

Copyright (c) 2017 Victor Berger and Victoria Brekenfeld

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
