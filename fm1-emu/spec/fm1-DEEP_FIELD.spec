# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DEEP_FIELD.webp

Name: fm1-DEEP_FIELD
Version: 1.11
Release: 1%{?dist}
Summary: A drone synth with velocity-sensitive keys. Press a key and a voice plays until you stop it: eight voices, thirteen sounds. Motion modes move them in your scale: single notes, chords, chord progressions, arpeggios. Chorus, delay and reverb with freeze. A mixer for drone, lead and effects.
License: MPL-2.0
URL: https://github.com/WisestWizard/deepfield
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/deepfield-1.11.fwsc

%description
A drone synth with velocity-sensitive keys. Press a key and a voice plays until you stop it: eight voices, thirteen sounds. Motion modes move them in your scale: single notes, chords, chord progressions, arpeggios. Chorus, delay and reverb with freeze. A mixer for drone, lead and effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.11-1
- update to Wed Dec 30 2026-1