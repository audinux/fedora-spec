# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Canvas.webp

Name: fm1-Canvas
Version: 1.0
Release: 1%{?dist}
Summary: Turns the FM-1's screen into a pixel art canvas. Two knobs move the cursor, the piano keys are 27 colours in nine shades each, and PLAY paints. With mirror drawing, area fill, undo, zoom, six saved pictures and grids from 16 to 240 squares across.
License: MPL-2.0
URL: https://github.com/saeen007/canvas
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/canvas-1.0.fwsc

%description
Turns the FM-1's screen into a pixel art canvas. Two knobs move the cursor, the piano keys are 27 colours in nine shades each, and PLAY paints. With mirror drawing, area fill, undo, zoom, six saved pictures and grids from 16 to 240 squares across.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Sat Jan 02 2027-1