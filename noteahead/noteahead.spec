# Status: active
# Tag: Editor, Audio, MIDI, Sequencer
# Type: Standalone
# Category: DAW, MIDI

Name: noteahead
Version: 14.2.2
Release: 1%{?dist}
Summary: A simple MIDI tracker and sequencer
License: GPL-2.0-or-later
URL: https://github.com/juzzlin/Noteahead
ExclusiveArch: x86_64 aarch64

Source0: https://github.com/juzzlin/Noteahead/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: alsa-lib-devel
BuildRequires: pkgconfig(jack)
BuildRequires: qt6-qtbase-devel
BuildRequires: qt6-qtdeclarative-devel
BuildRequires: qt6-qttools-devel
BuildRequires: qt6-linguist
BuildRequires: rtaudio-devel
BuildRequires: rtmidi-devel
BuildRequires: libsndfile-devel
BuildRequires: desktop-file-utils
BuildRequires: libappstream-glib

%description
A simple MIDI tracker and sequencer for Linux focusing on ease of use. There are no audio tracks, only MIDI.
Noteahead is designed to be especially a MIDI tracker so it has/will have features that make MIDI sequencing
as easy as possible, e.g. setting filter cutoff or changing patch on-the-fly without entering cryptic hex
values on a panning column.
Noteahead is still a work in progress and there's a lot of limitations and missing features.
However, I'm already using it for my own music.

%prep
%autosetup -n Noteahead-%{version}

sed -i -e "s/Categories=Audio;/Categories=Audio;AudioVideo/g" data/linux/noteahead.desktop
sed -i -e "/<screenshots>/d" data/linux/noteahead.appdata.xml
sed -i -e "/<\/screenshots>/d" data/linux/noteahead.appdata.xml

# Remove all the -march=x86-64-2 and -march=native flags
sed -i -e "/-march/d" CMakeLists.txt

%build

%set_build_flags
export LDFLAGS="`pkg-config --libs-only-L jack` $LDFLAGS"

%cmake -DBUILD_TESTS=OFF \
       -DENABLE_JACK_SUPPORT=ON
%cmake_build

%install

%cmake_install

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/%{name}.desktop
appstream-util validate-relax --nonet %{buildroot}/%{_datadir}/metainfo/noteahead.appdata.xml

%files
%doc CHANGELOG README.md
%license COPYING
%{_bindir}/*
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/256x256/apps/*.png
%{_datadir}/metainfo/noteahead.appdata.xml
%{_datadir}/pixmaps/*.png
%{_datadir}/mime/packages/noteahead.xml

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 14.2.2-1
- update to 14.2.2-1

* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 14.2.1-1
- update to 14.2.1-1

* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 14.2.0-1
- update to 14.2.0-1

* Tue Dec 15 2026 Yann Collette <ycollette.nospam@free.fr> - 14.1.0-1
- update to 14.1.0-1

* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 14.0.0-1
- update to 14.0.0-1

* Sun Nov 22 2026 Yann Collette <ycollette.nospam@free.fr> - 13.0.0-1
- update to 13.0.0-1

* Tue Nov 17 2026 Yann Collette <ycollette.nospam@free.fr> - 12.1.1-1
- update to 12.1.1-1

* Sun Nov 15 2026 Yann Collette <ycollette.nospam@free.fr> - 12.1.0-1
- update to 12.1.0-1

* Sun Nov 08 2026 Yann Collette <ycollette.nospam@free.fr> - 12.0.0-1
- update to 12.0.0-1

* Tue Nov 03 2026 Yann Collette <ycollette.nospam@free.fr> - 11.1.0-1
- update to 11.1.0-1

* Mon Nov 02 2026 Yann Collette <ycollette.nospam@free.fr> - 11.0.0-1
- update to 11.0.0-1

* Sun Oct 18 2026 Yann Collette <ycollette.nospam@free.fr> - 10.0.0-1
- update to 10.0.0-1

* Fri Oct 02 2026 Yann Collette <ycollette.nospam@free.fr> - 9.0.0-1
- update to 9.0.0-1

* Mon Sep 21 2026 Yann Collette <ycollette.nospam@free.fr> - 8.0.0-1
- update to 8.0.0-1

* Thu Sep 10 2026 Yann Collette <ycollette.nospam@free.fr> - 7.5.0-1
- update to 7.5.0-1

* Sat Sep 05 2026 Yann Collette <ycollette.nospam@free.fr> - 7.4.0-1
- update to 7.4.0-1

* Mon Aug 31 2026 Yann Collette <ycollette.nospam@free.fr> - 7.2.1-1
- update to 7.2.1-1

* Sun Aug 23 2026 Yann Collette <ycollette.nospam@free.fr> - 7.1.0-1
- update to 7.1.0-1

* Thu Aug 20 2026 Yann Collette <ycollette.nospam@free.fr> - 7.0.0-1
- update to 7.0.0-1

* Sun Aug 02 2026 Yann Collette <ycollette.nospam@free.fr> - 6.0.0-1
- update to 6.0.0-1

* Mon Jul 13 2026 Yann Collette <ycollette.nospam@free.fr> - 5.0.0-1
- update to 5.0.0-1

* Thu Jun 18 2026 Yann Collette <ycollette.nospam@free.fr> - 4.1.0-1
- update to 4.1.0-1

* Sun Jun 14 2026 Yann Collette <ycollette.nospam@free.fr> - 4.0.0-1
- update to 4.0.0-1

* Thu Jun 04 2026 Yann Collette <ycollette.nospam@free.fr> - 3.2.0-1
- update to 3.2.0-1

* Sun May 31 2026 Yann Collette <ycollette.nospam@free.fr> - 3.1.0-1
- update to 3.1.0-1

* Sun May 10 2026 Yann Collette <ycollette.nospam@free.fr> - 3.0.0-1
- update to 3.0.0-1

* Wed Apr 22 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to 2.1.0-1

* Mon Apr 13 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-1
- update to 2.0.0-1

* Thu Mar 26 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.1-1
- update to 1.8.1-1

* Wed Mar 04 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.0-1
- update to 1.8.0-1

* Thu Feb 12 2026 Yann Collette <ycollette.nospam@free.fr> - 1.7.1-1
- update to 1.7.1-1

* Sun Feb 08 2026 Yann Collette <ycollette.nospam@free.fr> - 1.7.0-1
- update to 1.7.0-1

* Tue Feb 03 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6.0-1
- update to 1.6.0-1

* Sat Jan 24 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.0-1
- update to 1.5.0-1

* Mon Jan 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-1
- update to 1.4.0-1

* Fri Jan 02 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.0-1
- update to 1.3.0-1

* Sun Dec 28 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-1
- update to 1.2.1-1

* Fri Dec 19 2025 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to 1.2.0-1

* Thu Dec 04 2025 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to 1.1.0-1

* Sat Nov 22 2025 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to 1.0.0-1

* Tue Nov 11 2025 Yann Collette <ycollette.nospam@free.fr> - 0.15.0-1
- update to 0.15.0-1

* Sun Oct 19 2025 Yann Collette <ycollette.nospam@free.fr> - 0.14.1-1
- update to 0.14.1-1

* Sat Oct 18 2025 Yann Collette <ycollette.nospam@free.fr> - 0.14.0-1
- update to 0.14.0-1

* Wed Oct 08 2025 Yann Collette <ycollette.nospam@free.fr> - 0.13.0-1
- update to 0.13.0-1

* Thu Sep 11 2025 Yann Collette <ycollette.nospam@free.fr> - 0.12.0-1
- update to 0.12.0-1

* Mon Jul 21 2025 Yann Collette <ycollette.nospam@free.fr> - 0.10.0-1
- update to 0.10.0-1

* Wed Jun 11 2025 Yann Collette <ycollette.nospam@free.fr> - 0.9.0-1
- update to 0.9.0-1

* Fri May 30 2025 Yann Collette <ycollette.nospam@free.fr> - 0.8.0-1
- update to 0.8.0-1

* Sun May 25 2025 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1
- update to 0.7.0-1

* Tue Apr 15 2025 Yann Collette <ycollette.nospam@free.fr> - 0.6.0-1
- initial build
