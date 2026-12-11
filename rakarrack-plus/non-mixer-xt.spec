# Status: active
# Tag: Audio, Mixer
# Type: Standalone
# Category: Audio, Tool
# Screenshot: nonmixerxt.png

Summary: Reboot of Non Mixer with eXTended LV2 support.
Name: non-mixer-xt
Version: 2.0.18
Release: 4%{?dist}
License: GPL-3.0-only
URL: https://github.com/Stazed/non-mixer-xt
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

# Usage: ./source-non-mixer-xt.sh <tag>
#        ./source-non-mixer-xt.sh 2.0.18

Source0: non-mixer-xt.tar.gz
Source1: source-non-mixer-xt.sh

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: clap-devel
BuildRequires: non-ntk-fluid
%if 0%{?fedora} >= 44
BuildRequires: fltk1.3-devel
BuildRequires: fltk1.3-fluid
BuildRequires: fltk1.3-static
%else
BuildRequires: fltk-devel
BuildRequires: fltk-fluid
BuildRequires: fltk-static
%endif
BuildRequires: ladspa-devel
BuildRequires: libXcursor-devel
BuildRequires: libXfixes-devel
BuildRequires: libXinerama-devel
BuildRequires: libXpm-devel
BuildRequires: liblo-devel
BuildRequires: liblrdf-devel
BuildRequires: libsigc++20-devel
BuildRequires: libsndfile-devel
BuildRequires: lilv-devel
BuildRequires: lv2-devel
BuildRequires: non-ntk-devel
BuildRequires: pango-devel
BuildRequires: pkgconfig(jack)
BuildRequires: suil-devel
BuildRequires: zix-devel
BuildRequires: desktop-file-utils

%description
Non-Mixer-XT is a reboot of original Non-Mixer with eXTended LV2 support.
LV2 support includes X11, ShowInterface and External custom UI support.
In addition, MIDI support with JACK timebase support and much more.
The generic parameter editor has been redesigned to accommodate larger
LV2 plugins, preset support and state save and restore.

%prep
%autosetup -n %{name}

%build

%cmake -DEnableOptimizations=OFF \
       -DEnableSSE=OFF \
       -DEnableSSE2=ON \
       -DNativeOptimizations=OFF \
       -DEnableLADSPASupport=ON \
       -DEnableLV2Support=ON \
       -DEnableCLAPSupport=ON \
       -DEnableVST2Support=ON \
       -DEnableVST3Support=ON
%cmake_build

%install
%cmake_install

sed -i -e "/Version=2.0/d" %{buildroot}/%{_datadir}/applications/midi-mapper-xt.desktop

desktop-file-install --vendor '' \
        --add-category=X-Sound \
        --add-category=Midi \
        --add-category=X-Jack \
        --dir %{buildroot}/%{_datadir}/applications \
        %{buildroot}/%{_datadir}/applications/*.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop

%files
%doc README.md
%license COPYING
%{_bindir}/*
%{_datadir}/applications/*
%{_datadir}/pixmaps/*
%{_datadir}/icons/hicolor/*
%{_datadir}/doc/non-mixer-xt/*

%changelog
* Fri Dec 11 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.18-2
- update to 2.0.18-2

* Sun Nov 08 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.17-2
- update to 2.0.17-2

* Mon Oct 12 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.16-2
- update to 2.0.16-2

* Sat May 30 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.15-2
- update to 2.0.15-2

* Wed Mar 25 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.14-2
- update to 2.0.14-2

* Tue Feb 24 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.13-2
- update to 2.0.13-2

* Fri Jan 09 2026 Yann Collette <ycollette dot nospam at free.fr> 2.0.12-2
- update to 2.0.12-2

* Sun Nov 16 2025 Yann Collette <ycollette dot nospam at free.fr> 2.0.11-2
- update to 2.0.11-2

* Wed Oct 08 2025 Yann Collette <ycollette dot nospam at free.fr> 2.0.10-2
- update to 2.0.10-2

* Tue Aug 12 2025 Yann Collette <ycollette dot nospam at free.fr> 2.0.9-2
- update to 2.0.9-2

* Wed Jul 09 2025 Yann Collette <ycollette dot nospam at free.fr> 2.0.8-2
- update to 2.0.8-2

* Tue Jan 14 2025 Yann Collette <ycollette dot nospam at free.fr> 2.0.7-2
- update to 2.0.7-2

* Fri Dec 06 2024 Yann Collette <ycollette dot nospam at free.fr> 2.0.6-2
- update to 2.0.6-2

* Thu Oct 03 2024 Yann Collette <ycollette dot nospam at free.fr> 2.0.4-2
- update to 2.0.4-2

* Wed Aug 21 2024 Yann Collette <ycollette dot nospam at free.fr> 2.0.3-2
- update to 2.0.3-2

* Sun Jul 21 2024 Yann Collette <ycollette dot nospam at free.fr> 2.0.2-4
- update to 2.0.2-4 - fix ladspa search path
- update to 2.0.2-3 - activate ladspa
- update to 2.0.2-2

* Thu Jul 04 2024 Yann Collette <ycollette dot nospam at free.fr> 2.0.1-2
- update to 2.0.1-2 - disable optimizations

* Tue Jun 18 2024 Yann Collette <ycollette dot nospam at free.fr> 2.0.1-1
- update to 2.0.1-1

* Sat Jun 08 2024 Yann Collette <ycollette dot nospam at free.fr> 2.0.0-1
- update to 2.0.0-1

* Thu May 16 2024 Yann Collette <ycollette dot nospam at free.fr> 1.3.3-1
- update to 1.3.3-1

* Mon Mar 11 2024 Yann Collette <ycollette dot nospam at free.fr> 1.3.2-1
- update to 1.3.2-1

* Thu Feb 08 2024 Yann Collette <ycollette dot nospam at free.fr> 1.3.1-1
- update to 1.3.1-1

* Thu Feb 01 2024 Yann Collette <ycollette dot nospam at free.fr> 1.3.0-1
- update to 1.3.0-1

* Fri Dec 08 2023 Yann Collette <ycollette dot nospam at free.fr> 1.1.0-1
- update to 1.1.0-1

* Tue Oct 31 2023 Yann Collette <ycollette dot nospam at free.fr> 1.0.6-1
- update to 1.0.6-1

* Thu Oct 26 2023 Yann Collette <ycollette dot nospam at free.fr> 1.0.5-1
- update to 1.0.5-1

* Sat Sep 09 2023 Yann Collette <ycollette dot nospam at free.fr> 1.0.4-1
- initial release
